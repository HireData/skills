Hi! Good idea, a short clip is an easy thing for them to pass around internally. I've made a rough storyboard and a draft animation. Before I render the final video, I need a few answers from you. A video can't carry any "ifs", so whatever it shows has to match their actual setup.

**What I propose**
- **Story in one sentence:** When you propose a candidate, the agent emails the CV to the hiring manager, sends a reminder if there's no answer, and writes the 👍 / 👎 straight back into your ATS.
- **Headline:** "Client feedback in your ATS. No chasing."
- **Format:** 16:9 (1920×1080), because it's client material and will probably end up in a deck or a Teams/Slack post. About 25 seconds, HireData style, with neutral names ("Your Agency", Sanne D., Mark V.). It never names the ATS or the client.

**Storyboard (draft, example names and timings)**
1. **0–4 s · Proposed:** The match card in "Your ATS" shows Sanne D. → status "Proposed to client". HireData and the inbox are still faint.
2. **4–8.5 s · CV sent:** Wires draw through the HireData mark. Mark V. gets an email with Sanne's CV and two buttons: 👍 Interested / 👎 Not a fit.
3. **8.5–12.5 s · Reminder:** A "⏳ 2 days, no answer" chip appears, and a reminder email replaces the first one.
4. **12.5–16 s · Answer:** Mark clicks 👍. Chip: "✓ A human makes the call".
5. **16–25 s · In your ATS:** "👍 Interested" travels back through HireData into the ATS. The status changes to "Client interested 👍" and the card shows "✓ Answer saved in your ATS". All steps light up, then the headline. The last screen holds for about 4 seconds.

**Questions (I need these before the final render)**
1. **Which client and which automation?** I want to check the real flow in the HireData MCP so the video only shows steps that exist. The MCP wasn't connected for this job, so nothing in the draft is verified yet. I would run: `getContext` (identity/workspaces) to find their workspace, `searchAutomations` (list, then show the proposal automation) for the trigger, steps and write-back, `searchEmailTemplates` for the proposal and reminder emails, `searchForms` if the 👍/👎 goes through a form, and `searchAutomationTriggers` for what starts it.
2. **The reminder:** When does it go out in their real setup? Demos often use a 2-minute wait, so I used "2 days" as a placeholder. Also: does the flow check whether Mark has already answered, or only whether the match is still at the same stage? If it doesn't check for an answer, I won't show "No answer? → reminder". I'll show a plain "after X days, a reminder goes out" instead.
3. **What exactly goes back into the ATS?** A status change on the match, a note, a task for the recruiter? And what happens after a 👎: is a reason asked, and is the recruiter alerted? I'd show whichever one is real.
4. **Email or WhatsApp** for the hiring manager, and is the CV **attached or sent as a link**? I assumed email, and the draft just shows a neutral "📄 CV" chip.
5. **Branding:** Should it be neutral HireData style ("Your Agency"), or their name and logo? Using their name or logo needs their written OK. Is English fine, or do they want Dutch as well?

Once I have these, it's one command to render the MP4 plus a last-frame JPG. I can also make a 1:1 version for their intranet or LinkedIn if that's useful.

**Files**
- Draft animation (opens and plays in any browser): `./candidate-proposal.html`
- Storyboard strip, 5 key frames with captions: `./storyboard.png`
- Single-frame checks (0, 2.5, 6.5, 11, 15, 17.2, 19, 24.9 s): `./frames/`
- Render scripts (a local copy; the output width is set with `OUT_W=1920` for 16:9) and fonts: `./scripts/`, `./fonts/`
- Not made yet, on purpose: the final MP4 and its last-frame JPG. They come after your answers, with `OUT_W=1920 node scripts/render.js candidate-proposal.html out/candidate-proposal.mp4`.
