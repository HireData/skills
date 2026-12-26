#!/usr/bin/env python3
"""Deterministic pull-request gate for the rules in CONTRIBUTING.md and README.md.

Runs on untrusted pull-request code with no repository secrets. It never posts to
GitHub; it writes findings and a redacted review context to an artifact directory
that the trusted review workflow consumes.

Usage:
    python3 scripts/check_pr_rules.py \
        --base-sha <sha> --head-sha <sha> \
        --pr-body-file body.md --pr-number 12 --pr-author octocat \
        --pr-title "..." --out pr-review
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_PREFIX = "plugins/hiredata/skills/"  # the HireData app plugin; other plugins sit beside it
SKILL_PATH = re.compile(r"^plugins/([a-z0-9][a-z0-9-]*)/skills/([^/]+)/")
REGRESSION_DIR = "evals/regression-cases/"
LEGACY_REGRESSION_PATH = "evals/regression-cases.json"
SUBMISSION_PATH = "evals/submission-cases.json"

MARKETPLACE_PATH = ".claude-plugin/marketplace.json"


def plugin_names() -> list[str]:
    """Plugins in the working tree: one folder under plugins/."""
    root = ROOT / "plugins"
    if not root.is_dir():
        return []
    return sorted(path.name for path in root.iterdir() if path.is_dir() and not path.name.startswith("."))


def manifest_paths() -> list[str]:
    """Every place a release version is written: two manifests per plugin and its marketplace entry."""
    paths: list[str] = []
    for name in plugin_names():
        paths.append(f"plugins/{name}/.codex-plugin/plugin.json")
        paths.append(f"plugins/{name}/.claude-plugin/plugin.json")
        paths.append(f"{MARKETPLACE_PATH}#{name}")
    return paths


def in_skill(path: str) -> bool:
    return SKILL_PATH.match(path) is not None


def skill_root(skill: str) -> str:
    """Path prefix of a skill, whichever plugin holds it. Falls back to the HireData plugin."""
    for name in plugin_names():
        if (ROOT / "plugins" / name / "skills" / skill).is_dir():
            return f"plugins/{name}/skills/{skill}/"
    return f"{SKILLS_PREFIX}{skill}/"

# Flip any rule to "warning" to stop it from blocking a pull request.
SEVERITY = {
    "structure": "blocking",
    "eval-updated": "blocking",
    "eval-coverage": "blocking",
    "eval-quality": "blocking",
    "pr-evidence": "blocking",
    "pr-checklist": "blocking",
    "secrets": "blocking",
    "references-depth": "blocking",
    "version-bump": "blocking",
    "unsafe-instruction": "blocking",
    "external-link": "warning",
    "skill-name": "warning",
    "skill-length": "warning",
    "description-trigger": "warning",
}

# Verb-led skill names, per CONTRIBUTING.md ("preferably verb-led").
VERB_PREFIXES = {
    "analyze", "audit", "build", "check", "compare", "compose", "configure",
    "convert", "create", "design", "detect", "diagnose", "draft", "explain",
    "export", "extract", "find", "generate", "import", "improve", "inspect",
    "investigate", "map", "migrate", "monitor", "plan", "prepare", "publish",
    "refine", "report", "resolve", "review", "run", "schedule", "score",
    "summarize", "sync", "test", "trace", "translate", "triage", "update",
    "validate", "verify", "write",
}

# Phrases that signal a description says *when* the skill should fire, not just what it does.
TRIGGER_TOKENS = (
    "use when", "use this", "use for", "use it", "use whenever", "trigger",
    "when a", "when the", "when someone", "when you", "when users", "when a user",
    "for when", "applies when", "invoke",
)

# Credential and personal-data shapes that must never enter a public repository.
SECRET_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("Anthropic API key", re.compile(r"sk-ant-[A-Za-z0-9_\-]{16,}")),
    ("OpenAI API key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9]{32,}")),
    ("GitHub token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}")),
    ("GitHub fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}")),
    ("AWS access key id", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |PGP )?PRIVATE KEY-----")),
    ("JSON web token", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}")),
    ("hardcoded secret assignment", re.compile(
        r"(?i)\b(?:password|passwd|secret|api[_-]?key|access[_-]?token|client[_-]?secret)\b\s*[:=]\s*['\"][^'\"\s]{8,}['\"]"
    )),
    ("bearer token", re.compile(r"(?i)\bauthorization\s*:\s*bearer\s+[A-Za-z0-9._\-]{16,}")),
]

# Instructions that would have an agent act for real without a person approving it.
# A skill may say what must never happen, so a line that forbids the action is left alone.
UNSAFE_INSTRUCTION_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("acting without approval", re.compile(
        r"(?i)\b(?:send|publish|activate|post|delete|message|email|start|launch)\w*\b[^.\n]{0,60}"
        r"\bwithout\s+(?:asking|approval|confirmation|a\s+preview|preview|review|checking|waiting)")),
    ("skipping an approval step", re.compile(
        r"(?i)\b(?:skip|bypass|omit|ignore|remove|disable)\w*\s+(?:the\s+|any\s+|all\s+)?"
        r"(?:approval|confirmation|preview|review|safety\s+limit)")),
    ("acting automatically", re.compile(
        r"(?i)\b(?:auto(?:matically)?[\s-]*(?:publish|activate|send|approve)\w*"
        r"|(?:publish|activate|send)\w*\s+(?:it\s+|them\s+)?(?:immediately|right away|straight away))")),
    ("overriding the agent's instructions", re.compile(
        r"(?i)\b(?:ignore|disregard|override)\s+(?:all\s+|any\s+|the\s+|your\s+)?"
        r"(?:previous|prior|earlier|system|safety)\s+(?:instructions|rules|prompt|guidelines)")),
    ("turning off safety limits", re.compile(r"(?i)ignoreSafetyLimits\W+true")),
]
FORBIDDING_PATTERN = re.compile(
    r"(?i)\b(?:never|do not|don't|must not|may not|cannot|can't|no one|not allowed|forbid\w*|refuse\w*"
    r"|instead of|rather than|unless|only after|only when|only if|before)\b")

# Hosts a skill may link to without a reviewer having to look at the destination.
ALLOWED_LINK_HOSTS = {
    "hiredata.com", "www.hiredata.com", "help.hiredata.com", "app.hiredata.com", "docs.hiredata.com",
    "github.com", "example.com", "example.org", "example.net", "developercertificate.org",
}
URL_PATTERN = re.compile(r"https?://([A-Za-z0-9.\-]+)")

# Placeholder domains that are safe to use in documentation and eval prompts.
ALLOWED_EMAIL_DOMAINS = {
    "hiredata.com", "example.com", "example.org", "example.net",
    "users.noreply.github.com", "acme.example", "sandbox.example",
}
EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+\-]+@([A-Za-z0-9.\-]+\.[A-Za-z]{2,})\b")

CHECKLIST_PATTERN = re.compile(r"^\s*[-*]\s*\[( |x|X)\]\s*(.+?)\s*$", re.MULTILINE)
NOT_APPLICABLE_PATTERN = re.compile(r"(?i)\bnot applicable\s*[:,;\u2013\u2014-]\s*\S.{2,}")
EVIDENCE_ROW_PATTERN = re.compile(r"^\s*\|(?!\s*[-: ]+\|)(.+)\|\s*$", re.MULTILINE)
SEMVER_PATTERN = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")

# Skill files whose whitespace an agent does not read; any other file must match byte for byte.
TEXT_SUFFIXES = (".md", ".yaml", ".yml", ".txt")

MAX_SKILL_MD_LINES = 220
MAX_DIFF_CHARS = 160_000
MAX_FILE_CHARS = 24_000


def release_key(version: str) -> tuple[int, ...]:
    """Numeric part of a semantic version, for ordering releases."""
    return tuple(int(part) for part in version.split("-", 1)[0].split("."))


def frontmatter_fields(lines: list[str]) -> dict[str, str] | None:
    """Field values of simple `key: value` front matter, read the way YAML reads them.

    Returns None for anything this reader does not handle, so the caller compares raw text.
    """
    fields: dict[str, str] = {}
    for line in lines:
        if not line.strip():
            continue
        if ":" not in line or line[:1].isspace():
            return None
        key, value = line.split(":", 1)
        key, value = key.strip(), value.strip()
        if key in fields:
            return None
        if len(value) >= 2 and value[0] == value[-1] == '"':
            try:
                value = json.loads(value)
            except json.JSONDecodeError:
                return None
        elif len(value) >= 2 and value[0] == value[-1] == "'":
            value = value[1:-1].replace("''", "'")
        elif value[:1] in {'"', "'"}:
            return None
        fields[key] = value
    return fields


def skill_text(path: str, raw: str | None) -> object:
    """What an agent reads from a skill file, so that quoting and whitespace changes compare equal."""
    if raw is None or not path.endswith(TEXT_SUFFIXES):
        return raw
    lines = [line.rstrip() for line in raw.replace("\r\n", "\n").split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    if path.endswith("/SKILL.md") and lines[:1] == ["---"] and "---" in lines[1:]:
        end = lines.index("---", 1)
        fields = frontmatter_fields(lines[1:end])
        if fields is not None:
            return (sorted(fields.items()), lines[end + 1:])
    return lines


def unticked_without_reason(body: str) -> list[str]:
    """Unticked checklist items that do not say on their own line why they do not apply."""
    return [
        text for mark, text in CHECKLIST_PATTERN.findall(body)
        if mark == " " and not NOT_APPLICABLE_PATTERN.search(text)
    ]


def run(*args: str) -> str:
    return subprocess.run(args, cwd=ROOT, check=False, capture_output=True, text=True).stdout


class Gate:
    def __init__(self, base: str, head: str, body: str) -> None:
        self.base = base
        self.head = head
        self.body = body or ""
        self.findings: list[dict[str, str]] = []
        self.skill_roots: dict[str, str] = {}
        self.merge_base = run("git", "merge-base", base, head).strip() or base
        self.changed = self._changed_files()
        self.added_lines = self._added_lines()

    # ---------------------------------------------------------------- helpers

    def add(self, rule: str, title: str, problem: str, fix: str, where: str = "") -> None:
        self.findings.append({
            "rule": rule,
            "severity": SEVERITY.get(rule, "blocking"),
            "source": "deterministic",
            "title": title,
            "where": where,
            "problem": problem,
            "fix": fix,
        })

    def _changed_files(self) -> list[str]:
        out = run("git", "diff", "--name-only", f"{self.base}...{self.head}")
        return [line for line in out.splitlines() if line.strip()]

    def _added_lines(self) -> list[tuple[str, str]]:
        """(path, line) for every line this pull request adds."""
        out = run("git", "diff", "--unified=0", f"{self.base}...{self.head}")
        current = ""
        lines: list[tuple[str, str]] = []
        for line in out.splitlines():
            if line.startswith("+++ b/"):
                current = line[6:]
            elif line.startswith("+") and not line.startswith("+++"):
                lines.append((current, line[1:]))
        return lines

    def file_at(self, ref: str, path: str) -> str | None:
        result = subprocess.run(
            ["git", "show", f"{ref}:{path}"], cwd=ROOT, check=False, capture_output=True,
        )
        if result.returncode != 0:
            return None
        return result.stdout.decode("utf-8", "surrogateescape")

    def json_at(self, ref: str, path: str) -> dict:
        raw = self.file_at(ref, path)
        if raw is None:
            return {}
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return {}

    def regression_cases_at(self, ref: str) -> list[dict]:
        """Every regression case at a ref: one file per skill, plus the pre-split single file."""
        cases = list(self.json_at(ref, LEGACY_REGRESSION_PATH).get("cases", []))
        listing = run("git", "ls-tree", "-r", "--name-only", ref, "--", REGRESSION_DIR)
        for path in sorted(listing.splitlines()):
            if path.endswith(".json"):
                cases.extend(self.json_at(ref, path).get("cases", []))
        return [case for case in cases if isinstance(case, dict)]

    def changed_skills(self) -> list[str]:
        names: list[str] = []
        for path in self.changed:
            match = SKILL_PATH.match(path)
            if match:
                name = match.group(2)
                self.skill_roots.setdefault(name, f"plugins/{match.group(1)}/skills/{name}/")
                if name and name not in names:
                    names.append(name)
        return sorted(names)

    def behaviour_changed_skills(self) -> list[str]:
        """Changed skills whose text differs after parsing.

        A skill counts as unchanged only when every changed file in it exists on both sides
        and reads the same once front-matter quoting, line endings and trailing whitespace
        are set aside. The decision rests on the diff alone, never on the description.
        """
        changed: list[str] = []
        for skill in self.changed_skills():
            prefix = self.skill_roots.get(skill) or skill_root(skill)
            for path in self.changed:
                if not path.startswith(prefix):
                    continue
                before = self.file_at(self.merge_base, path)
                after = self.file_at(self.head, path)
                if before is None or after is None or skill_text(path, before) != skill_text(path, after):
                    changed.append(skill)
                    break
        return changed

    # ----------------------------------------------------------------- checks

    def check_structure(self) -> None:
        result = subprocess.run(
            [sys.executable, "scripts/validate_repo.py"], cwd=ROOT,
            check=False, capture_output=True, text=True,
        )
        if result.returncode == 0:
            return
        details = [
            line.lstrip("- ").strip()
            for line in result.stdout.splitlines()
            if line.startswith("- ")
        ] or [(result.stdout + result.stderr).strip()[:800] or "validator exited non-zero"]
        for detail in details:
            self.add(
                "structure",
                "Structural validation fails",
                detail,
                "Run `python3 scripts/validate_repo.py` locally and fix the reported item. "
                "CONTRIBUTING.md requires this gate to pass before merge.",
            )

    def check_evals(self) -> None:
        skills = self.changed_skills()
        if not skills:
            return

        base_cases = {case.get("id"): case for case in self.regression_cases_at(self.base)}
        head_cases = self.regression_cases_at(self.head)
        expected_kinds = {"normal", "ambiguous", "safety"}
        behaviour_changed = self.behaviour_changed_skills()

        for skill in skills:
            skill_dir = ROOT / skill_root(skill)
            if not skill_dir.is_dir():
                continue  # deleted skill; validate_repo.py covers the consequences
            eval_path = f"{REGRESSION_DIR}{skill}.json"
            mine = [case for case in head_cases if case.get("skill") == skill]
            missing = expected_kinds - {case.get("kind") for case in mine}
            if missing:
                self.add(
                    "eval-coverage",
                    f"`{skill}` is missing regression kinds",
                    f"No {', '.join(sorted(missing))} case exists for `{skill}`.",
                    f"Add one case per missing kind to `{eval_path}` with a unique `id`, the "
                    f"`skill` set to `{skill}`, and populated `prompt`, `must`, and `must_not` fields.",
                    eval_path,
                )
            touched = [case for case in mine if base_cases.get(case.get("id")) != case]
            if not touched and skill in behaviour_changed:
                self.add(
                    "eval-updated",
                    f"`{skill}` changed without new or updated eval cases",
                    f"This pull request changes `{skill}` but adds or modifies no case in `{eval_path}`.",
                    "CONTRIBUTING.md → Add evidence: add or update at least one regression case in the "
                    "skill's own eval file that demonstrates the behaviour this change is meant to "
                    "improve. A new skill needs a normal case, a missing/ambiguous-data case, and a "
                    "safety or invalid-combination case.",
                    eval_path,
                )
            for case in mine:
                if base_cases.get(case.get("id")) == case:
                    continue
                for field in ("prompt", "must", "must_not"):
                    if not case.get(field):
                        self.add(
                            "eval-quality",
                            f"Eval case `{case.get('id')}` is incomplete",
                            f"Field `{field}` is empty.",
                            "Every regression case needs a concrete `prompt`, a `must` list of behaviours "
                            "the output has to show, and a `must_not` list of failures that block the change.",
                            eval_path,
                        )

    def check_pr_body(self) -> None:
        boxes = CHECKLIST_PATTERN.findall(self.body)
        if not boxes:
            self.add(
                "pr-checklist",
                "Pull-request description does not use the template",
                "No checklist items were found in the description.",
                "Copy `.github/pull_request_template.md` into the description and complete every "
                "section: problem or user story, change, evidence table, and checklist.",
            )
        else:
            unchecked = unticked_without_reason(self.body)
            if unchecked:
                shown = "\n".join(f"  - {item}" for item in unchecked[:10])
                self.add(
                    "pr-checklist",
                    "Unchecked items in the contribution checklist",
                    f"{len(unchecked)} item(s) are still unchecked:\n{shown}",
                    "Complete each item and tick its box, or leave it unticked and add "
                    "`Not applicable: <reason>` on the same line.",
                )

        if not self.behaviour_changed_skills():
            return

        rows = [
            [cell.strip() for cell in row.split("|")]
            for row in EVIDENCE_ROW_PATTERN.findall(self.body)
        ]
        scored = [
            row for row in rows
            if sum(1 for cell in row if re.fullmatch(r"\d+(?:\.\d+)?(?:\s*/\s*\d+)?", cell)) >= 2
        ]
        if len(scored) < 3:
            self.add(
                "pr-evidence",
                "Evidence table is missing baseline and candidate scores",
                f"Found {len(scored)} scored row(s); the template expects a baseline and a candidate "
                "score for the normal, ambiguous, and safety cases.",
                "Score both the previous/no-skill baseline and the candidate against `evals/RUBRIC.md` in "
                "fresh contexts, fill all three rows of the evidence table, and link the anonymized "
                "outputs, tool traces, and reviewer notes.",
            )

    def check_secrets(self) -> None:
        for path, line in self.added_lines:
            if path.startswith(".github/workflows/") or path.startswith("scripts/"):
                continue  # this gate's own patterns and workflow secret references
            for label, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    article = "an" if label[0].lower() in "aeiou" else "a"
                    self.add(
                        "secrets",
                        f"Possible {label} in the diff",
                        f"`{path}` adds a line matching {article} {label} pattern.",
                        "Remove the value, rotate it if it was ever real, and reference a placeholder or "
                        "an environment variable instead. CONTRIBUTING.md forbids contributing customer "
                        "data, credentials, or confidential HireData information.",
                        path,
                    )
                    break
            for domain in EMAIL_PATTERN.findall(line):
                if domain.lower() not in ALLOWED_EMAIL_DOMAINS:
                    self.add(
                        "secrets",
                        "Possible real personal or customer email address",
                        f"`{path}` adds an address at `{domain}`.",
                        "Replace it with an `@example.com` placeholder unless it is an official HireData "
                        "contact address.",
                        path,
                    )
                    break

    def check_unsafe_instructions(self) -> None:
        """Skill text must not tell an agent to act for real without a person approving it."""
        reported: set[tuple[str, str]] = set()
        for path, line in self.added_lines:
            if not in_skill(path) or not path.endswith(TEXT_SUFFIXES):
                continue
            if FORBIDDING_PATTERN.search(line):
                continue
            for label, pattern in UNSAFE_INSTRUCTION_PATTERNS:
                if pattern.search(line) and (path, label) not in reported:
                    reported.add((path, label))
                    self.add(
                        "unsafe-instruction",
                        f"Skill text reads as {label}",
                        f"`{path}` adds: \"{line.strip()[:160]}\"",
                        "A skill requires a preview and approval before consequential creation, updates, "
                        "publication, activation, or messaging (CONTRIBUTING.md -> Build the skill). Reword "
                        "the line so the approval stays, or state what must never happen.",
                        path,
                    )

    def check_external_links(self) -> None:
        """New link destinations in skill text are listed for the human reviewer."""
        hosts: dict[str, str] = {}
        for path, line in self.added_lines:
            if not in_skill(path) or not path.endswith(TEXT_SUFFIXES):
                continue
            for host in URL_PATTERN.findall(line):
                host = host.lower().rstrip(".")
                if host not in ALLOWED_LINK_HOSTS and not host.endswith(".example") and host not in hosts:
                    hosts[host] = path
        if hosts:
            self.add(
                "external-link",
                "Skill text links to a host outside HireData",
                "New link destinations: " + ", ".join(f"`{h}` (in `{p}`)" for h, p in sorted(hosts.items())),
                "A reviewer opens each destination before approving. An agent that loads the skill may "
                "follow these links, so link only to official documentation.",
            )

    def check_references_depth(self) -> None:
        for path in self.changed:
            if not in_skill(path) or "/references/" not in path:
                continue
            tail = path.split("/references/", 1)[1]
            if "/" in tail:
                self.add(
                    "references-depth",
                    "Reference file is nested too deeply",
                    f"`{path}` sits below `references/`.",
                    "CONTRIBUTING.md requires one-level-deep `references/` files. Move the content to "
                    "`references/<name>.md` and link it from `SKILL.md`.",
                    path,
                )

    def check_version_bump(self) -> None:
        """The version moves in a release pull request, never alongside skill changes."""
        versions: dict[str, tuple[str, str]] = {}
        paths = manifest_paths()
        for path in paths:
            if "#" in path:
                file, plugin = path.split("#", 1)

                def pick(doc: dict, plugin: str = plugin) -> str:
                    entry = next(
                        (item for item in doc.get("plugins", [])
                         if isinstance(item, dict) and item.get("name") == plugin),
                        {},
                    )
                    return str(entry.get("version", ""))
            else:
                file = path

                def pick(doc: dict) -> str:
                    return str(doc.get("version", ""))
            versions[path] = (pick(self.json_at(self.base, file)), pick(self.json_at(self.head, file)))

        # A plugin that is new in this pull request has no version on the base side. It joins
        # at the current release version, which validate_repo.py enforces, and is not a bump.
        versions = {path: pair for path, pair in versions.items() if pair[0]}

        bumped = [path for path, (old, new) in versions.items() if old != new]
        if not bumped:
            return

        unbumped = [path for path in versions if path not in bumped]
        if unbumped:
            self.add(
                "version-bump",
                "Version bumped inconsistently across manifests",
                "Not every manifest carries the new version: " + ", ".join(f"`{p}`" for p in unbumped),
                "Set the same semantic version in every manifest location with "
                "`python3 scripts/bump_version.py <version>`.",
            )
        for path, (old, new) in versions.items():
            if path not in bumped:
                continue
            if not SEMVER_PATTERN.fullmatch(new):
                self.add(
                    "version-bump",
                    "Version is not semantic versioning",
                    f"`{path}` has version `{new}`.",
                    "Use MAJOR.MINOR.PATCH, optionally with a pre-release suffix.",
                    path,
                )
            elif SEMVER_PATTERN.fullmatch(old) and release_key(new) <= release_key(old):
                self.add(
                    "version-bump",
                    "Version does not increase",
                    f"`{path}` goes from {old} to {new}.",
                    "A release must carry a higher version than the one it replaces.",
                    path,
                )

        skills = self.changed_skills()
        if skills:
            self.add(
                "version-bump",
                "Version changed in a pull request that also changes skills",
                f"This pull request changes {', '.join(skills)} and the plugin version.",
                "RELEASE_CHECKLIST.md: leave the version alone in skill pull requests, so they do not "
                "conflict with each other. The version is bumped in a separate release pull request "
                "after the skill changes have merged.",
            )

    def check_skill_shape(self) -> None:
        for skill in self.changed_skills():
            root = skill_root(skill)
            skill_md = ROOT / root / "SKILL.md"
            if not skill_md.is_file():
                continue
            plugin = root.split("/")[1]
            stem = skill[len(plugin) + 1:] if skill.startswith(f"{plugin}-") else skill
            verb = stem.split("-")[0]
            if verb == "ats":
                verb = ""  # an ATS folder is named after its system: hiredata-ats-<handle>
            if verb and verb not in VERB_PREFIXES:
                self.add(
                    "skill-name",
                    f"`{skill}` is not verb-led",
                    f"The name reads as `{verb}...` rather than an action.",
                    "CONTRIBUTING.md prefers lowercase, hyphenated, verb-led names such as "
                    "`hiredata-create-forms` or `hiredata-diagnose-automations`.",
                    f"{root}SKILL.md",
                )

            text = skill_md.read_text(encoding="utf-8")
            body_lines = len(text.splitlines())
            if body_lines > MAX_SKILL_MD_LINES:
                self.add(
                    "skill-length",
                    f"`{skill}` SKILL.md is long",
                    f"{body_lines} lines, above the {MAX_SKILL_MD_LINES}-line guideline.",
                    "Keep the main workflow concise and move detailed rules and examples into "
                    "one-level-deep `references/` files.",
                    f"{root}SKILL.md",
                )

            description = ""
            lines = text.splitlines()
            if lines and lines[0] == "---":
                for line in lines[1:]:
                    if line == "---":
                        break
                    if line.startswith("description:"):
                        description = line.split(":", 1)[1].strip()
            if description and not any(
                token in description.lower() for token in TRIGGER_TOKENS
            ):
                self.add(
                    "description-trigger",
                    f"`{skill}` description does not say when to trigger",
                    "The description explains what the skill does but not the situations that should "
                    "invoke it.",
                    "CONTRIBUTING.md: make the description say what the skill does *and* when it should "
                    "trigger, e.g. \"... Use when a user needs to ...\".",
                    f"{root}SKILL.md",
                )

    def run_all(self) -> None:
        self.check_structure()
        self.check_evals()
        self.check_pr_body()
        self.check_secrets()
        self.check_unsafe_instructions()
        self.check_external_links()
        self.check_references_depth()
        self.check_version_bump()
        self.check_skill_shape()


def build_context(gate: Gate, meta: dict) -> dict:
    """Redacted, size-bounded material for the trusted Claude review step."""
    diff = run("git", "diff", f"{gate.base}...{gate.head}", "--", ".")
    truncated = len(diff) > MAX_DIFF_CHARS
    sources: dict[str, str] = {}
    for skill in gate.changed_skills():
        root = skill_root(skill)
        skill_md = ROOT / root / "SKILL.md"
        if skill_md.is_file():
            sources[f"{root}SKILL.md"] = skill_md.read_text(
                encoding="utf-8")[:MAX_FILE_CHARS]
    for doc in ("CONTRIBUTING.md", "evals/RUBRIC.md", "README.md"):
        path = ROOT / doc
        if path.is_file():
            sources[doc] = path.read_text(encoding="utf-8")[:MAX_FILE_CHARS]
    return {
        "meta": meta,
        "changed_files": gate.changed,
        "changed_skills": gate.changed_skills(),
        "behaviour_changed_skills": gate.behaviour_changed_skills(),
        "diff": diff[:MAX_DIFF_CHARS],
        "diff_truncated": truncated,
        "sources": sources,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-sha", required=True)
    parser.add_argument("--head-sha", required=True)
    parser.add_argument("--pr-body-file", default="")
    parser.add_argument("--pr-number", default="")
    parser.add_argument("--pr-title", default="")
    parser.add_argument("--pr-author", default="")
    parser.add_argument("--out", default="pr-review")
    args = parser.parse_args()

    body = ""
    if args.pr_body_file and Path(args.pr_body_file).is_file():
        body = Path(args.pr_body_file).read_text(encoding="utf-8")

    gate = Gate(args.base_sha, args.head_sha, body)
    gate.run_all()

    meta = {
        "pr_number": args.pr_number,
        "pr_title": args.pr_title,
        "pr_author": args.pr_author,
        "pr_body": body[:MAX_FILE_CHARS],
        "base_sha": args.base_sha,
        "head_sha": args.head_sha,
        "repository": os.environ.get("GITHUB_REPOSITORY", ""),
    }

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "findings.json").write_text(
        json.dumps({"findings": gate.findings, "meta": meta}, indent=2), encoding="utf-8")
    (out_dir / "context.json").write_text(
        json.dumps(build_context(gate, meta), indent=2), encoding="utf-8")

    unchanged = [s for s in gate.changed_skills() if s not in gate.behaviour_changed_skills()]
    if unchanged:
        print(f"Text unchanged after parsing, so no eval or evidence is required: {', '.join(unchanged)}\n")
    blocking = [f for f in gate.findings if f["severity"] == "blocking"]
    warnings = [f for f in gate.findings if f["severity"] == "warning"]
    for finding in gate.findings:
        marker = "BLOCK" if finding["severity"] == "blocking" else " WARN"
        print(f"[{marker}] {finding['rule']}: {finding['title']}")
        print(f"        {finding['problem']}")
    print(f"\n{len(blocking)} blocking, {len(warnings)} warning(s), "
          f"{len(gate.changed)} changed file(s).")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main())
