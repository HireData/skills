# Campaign report queries

All of this comes from `queryStatistics`, source `emails`. Call
`queryStatistics (operation: capabilities)` with `sources: ["emails"]` **before the first query**.
The payloads below are templates: check every field name, type value and operator against what
capabilities returns, and adapt them where the live list differs. Follow the source's own
guidance in that response when it differs from this file.

Contents:

1. The main call
2. All readers and all clickers
3. Timing of the first open
4. Constraints that are easy to get wrong

---

## 1. The main call

One call, four queries. Replace `<automation_id>` (an integer) and the period. Start the period
on the send date and end it today; a campaign keeps collecting opens for days.

```json
{
  "workspace": "<id>",
  "operation": "query",
  "arguments": {
    "period": { "from": "<send date YYYY-MM-DD>", "to": "<today YYYY-MM-DD>" },
    "queries": [
      {
        "name": "funnel",
        "source": "emails",
        "metrics": [
          { "name": "emails", "aggregation": "count_distinct", "field": "provider_message_id" },
          { "name": "people", "aggregation": "count_distinct", "field": "email" },
          { "name": "orgs", "aggregation": "count_distinct", "field": "email_org_domain" }
        ],
        "groupBy": ["type"],
        "filters": [{ "field": "automation_id", "operator": "equals", "value": "<automation_id>" }]
      },
      {
        "name": "human_opens",
        "source": "emails",
        "metrics": [
          { "name": "opens", "aggregation": "count" },
          { "name": "first_open", "aggregation": "min", "field": "timestamp" },
          { "name": "first_open_s", "aggregation": "min", "field": "seconds_since_send" }
        ],
        "groupBy": ["email", "receiver_name", "email_org_domain"],
        "filters": [
          { "field": "automation_id", "operator": "equals", "value": "<automation_id>" },
          { "field": "type", "operator": "equals", "value": "open" },
          { "field": "is_machine_open", "operator": "equals", "value": false },
          { "field": "is_mpp_open", "operator": "equals", "value": false },
          { "field": "platform_is_bot", "operator": "equals", "value": false },
          { "field": "platform_bot_name", "operator": "equals", "value": "" }
        ],
        "sort": [{ "field": "opens", "direction": "desc" }],
        "limit": 1000
      },
      {
        "name": "clicks",
        "source": "emails",
        "metrics": [
          { "name": "clicks", "aggregation": "count" },
          { "name": "first_click_s", "aggregation": "min", "field": "seconds_since_send" },
          { "name": "last_click_s", "aggregation": "max", "field": "seconds_since_send" }
        ],
        "groupBy": ["email", "receiver_name", "url_path", "platform_is_bot", "platform_bot_name"],
        "filters": [
          { "field": "automation_id", "operator": "equals", "value": "<automation_id>" },
          { "field": "type", "operator": "equals", "value": "click" }
        ],
        "limit": 1000
      },
      {
        "name": "failed",
        "source": "emails",
        "metrics": [{ "name": "emails", "aggregation": "count_distinct", "field": "provider_message_id" }],
        "groupBy": ["email", "type", "classification"],
        "filters": [
          { "field": "automation_id", "operator": "equals", "value": "<automation_id>" },
          { "field": "type", "operator": "includes", "value": ["bounce", "blocked", "dropped", "spamreport", "unsubscribe"] }
        ],
        "limit": 1000
      }
    ]
  }
}
```

What to do with each result:

- **funnel**: `processed` is sent. Delivered for the report is sent minus the addresses in
  `failed` with type bounce, blocked or dropped (see §4). The denominator for every rate is
  **people delivered**: the `people` value of `delivered`, minus the people in `failed` with type
  bounce, blocked or dropped. `open` here includes machine opens: use it only for the footnote.
- **human_opens**: one row per reader. Count the rows for "read", count rows with
  `opens >= 3` for repeat readers, count distinct `email_org_domain` for organisations reached.
  Drop internal domains before counting.
- **clicks**: one row per person per link. Rows with `platform_is_bot` true or a non-empty
  `platform_bot_name` are bot activity. Sum the rest per person, then apply the checks in
  [bots.md](bots.md), starting with the burst rule (3+ links within ~10 seconds). For a business
  list, run the scanner check in §5 as well.
- **failed**: two lists. Bounce (permanent), dropped, spam report and unsubscribe go on the
  clean-up list. Blocked (a temporary or policy refusal) goes on a separate "retry or check" list:
  it is not delivered for this send, but the address may still work. `classification` gives the
  reason (for example `Invalid Address`, `Technical`, `Reputation`).

## 2. Big campaigns and campaigns split over several automations

`limit` is capped at 1000 rows per query. Above roughly 1000 readers, switch modes:

- **Counts without groupBy on `email`.** Get readers, clickers and failures as
  `count_distinct` on `email`, grouped by `automation_id` for a per-segment table.
- **Per-person lists only for clickers and repeat readers.** Sort readers by `opens` descending
  so the top 1000 includes every repeat reader; check that the last row is below 3.
- **Deliver the lists as CSV attachments**, not as report pages. A report with 1,600 names is
  not read.
- **Check clickers' opens of any kind** with one extra query: filter `type = open` and
  `email includes [the clicker addresses]`, grouped by `email`, `is_machine_open`,
  `is_mpp_open`, `platform_is_bot`, `platform_bot_name`. This is what the bot check needs.

A newsletter is often sent as one automation per branch or segment (for example eight weekly
vacancy mails, one per location). Treat them as one campaign with `automation_id includes
[...]`, and show a per-segment table. `automation_id` in the statistics is an integer; match it
to the automation names via the `automations` statistics source (`id`, `total_runs`) or the
automation list.

For the total row, run the funnel **without** grouping on `automation_id`: `count_distinct` on
`email` then counts each person once across all automations. Summing the per-automation rows
counts people twice.

Leave internal recipients out with a filter on `email_org_domain notEquals <own domain>`.

Also add a **top links** query (`groupBy: ["url_host", "url_path"]`, type click, count
distinct `email`): what people clicked is often the most useful finding of a newsletter.

## 2b. Comparing several campaigns

To show a trend (for example the last five weekly newsletters), compare like with like: same
kind of list, same campaign family. Do not put a candidate newsletter and a client newsletter on
one line; show them side by side instead, because scanner levels differ completely.

Run the funnel and readers queries once with `groupBy: ["automation_id", ...]` over all
automations of all campaigns, and map automation IDs to campaigns yourself. Run the per-person
click query **once per campaign** (several named queries in one call): a single query over all
campaigns hits the 1000-row limit and silently drops clickers. Query names must be lowercase
(`wk45`, `client_nov`), or the call is rejected.

Apply the same bot rules to every campaign and say so, otherwise the trend is an artefact.

## 3. Timing of the first open

Use `first_open_s` from `human_opens` to bucket readers by how long after sending they first
opened. Buckets that read well in a report: under 15 minutes, 15-60 minutes, 1-3 hours, later the
same day, the next day, later. Most readers open within the first hour; late readers are worth
mentioning because a resend reaches them too.

## 4. Constraints that are easy to get wrong

- **One email produces several rows**, one per event. Use `count_distinct` on
  `provider_message_id` for emails and on `email` for people. `count` is only right for "how
  many times did this person open".
- **Delivered and bounced overlap.** Some messages are accepted (`delivered`) and rejected later
  (`bounce`), so `delivered` overstates what arrived. Subtract the later bounces and blocks, and
  say you did.
- **Timestamps are UTC.** Convert before printing.
- **`automation_id` is an integer**; the automation list shows it next to the UUID.
- **Machine opens are big.** On most lists a large share of raw "openers" are machine or proxy
  opens. Never print the raw number as the headline.
- **`receiver_name` comes from the ATS**, not from the mailbox. A wrong name there is a data
  problem in the ATS, not in HireData.
- **`email` is personal data.** Treat every output containing it as confidential.
- **Results over the token limit are saved to a file.** Large per-person queries come back as a
  file path; parse it with a script rather than re-running with a smaller limit.

## 5. Scanner check for business lists

One call. The first query gives, per clicker, how many links, how fast and with which browser;
the second gives their opens of any kind; the third compares unsubscribe-page visits with real
unsubscribes.

```json
{
  "workspace": "<id>",
  "operation": "query",
  "arguments": {
    "period": { "from": "<send date>", "to": "<today>" },
    "queries": [
      {
        "name": "clicks_ua",
        "source": "emails",
        "metrics": [
          { "name": "clicks", "aggregation": "count" },
          { "name": "links", "aggregation": "count_distinct", "field": "url_path" },
          { "name": "first_s", "aggregation": "min", "field": "seconds_since_send" },
          { "name": "last_s", "aggregation": "max", "field": "seconds_since_send" }
        ],
        "groupBy": ["email", "platform_browser_name", "platform_os_name", "platform_client_type", "platform_device_type"],
        "filters": [
          { "field": "automation_id", "operator": "equals", "value": "<automation_id>" },
          { "field": "type", "operator": "equals", "value": "click" }
        ],
        "limit": 1000
      },
      {
        "name": "opens_any",
        "source": "emails",
        "metrics": [
          { "name": "opens", "aggregation": "count" },
          { "name": "first_s", "aggregation": "min", "field": "seconds_since_send" }
        ],
        "groupBy": ["email", "is_machine_open", "is_mpp_open", "platform_is_bot", "platform_bot_name"],
        "filters": [
          { "field": "automation_id", "operator": "equals", "value": "<automation_id>" },
          { "field": "type", "operator": "equals", "value": "open" }
        ],
        "limit": 1000
      },
      {
        "name": "unsubscribes",
        "source": "emails",
        "metrics": [{ "name": "people", "aggregation": "count_distinct", "field": "email" }],
        "groupBy": ["type"],
        "filters": [
          { "field": "automation_id", "operator": "equals", "value": "<automation_id>" },
          { "field": "type", "operator": "includes", "value": ["unsubscribe", "unsubscribe_visit"] }
        ]
      }
    ]
  }
}
```

Per clicker, combine the rows: links = the highest `links`, first = lowest `first_s`, last =
highest `last_s`. Then:

- **Burst**: links ≥ 3 and last − first ≤ 10 seconds → scanner.
- **Fake open**: a burst clicker whose "human" open comes within 60 seconds of the first click →
  remove them from readers too.
- **Confirm**: most bursts share one browser/OS/device combination; unsubscribe visits are far
  above unsubscribes.
- If `opens_any` is truncated, say that "no open" counts may be too high.

Report raw and cleaned numbers side by side, and label the cleaned ones as estimates.
