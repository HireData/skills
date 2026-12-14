# Report structure

Build every report from [report-template.html](report-template.html): fill the placeholders,
repeat the marked blocks, delete the optional blocks that do not apply. Do not design a new
layout. Keep the order below; shorten or drop pages for a small campaign.

## Rules for every page

- **HireData branding by default**: the logo in the template, teal `#00A0AE` for read, orange
  `#F07B2B` for clicked, navy `#0F132F` for text, and the system font stack in the template. Do
  not load web fonts: a report that holds personal data must not make requests to third parties
  when it is opened. Use the client's branding only when the user asks for it and supplies the
  logo and colours; then swap those values and keep the layout.
- **A count of people always comes with its percentage, and a percentage with its count**, in
  the tiles, the headline table and every per-segment row. "542 readers" alone or "34.4%" alone
  is not enough.
- **Divide people by people.** A read or click rate is people who read or clicked divided by
  people delivered, at the same level: per row, the people delivered by that automation; for the
  total, distinct people delivered across all of them. Never divide people by emails: when some
  people receive several automations, that understates the rate.

## Page 1 · The result

- **Headline as a sentence with the numbers in it**, for example "The mail of 12 March: 66
  readers at 56 agencies, 2 clicked through". Not "Campaign report".
- One line of context: who sent what, when, through which automation, and who is left out
  (internal and test addresses).
- **Four number tiles**, percentage large and the count of people under it: Delivered (% of
  sent), Read (% of people delivered, plus the number of organisations), Clicked (% of people
  delivered, plus the share of readers who clicked), Unsubscribed (% of people delivered, plus
  spam complaints). Read and Clicked are people only.
- **Bot activity line** directly under the tiles, in a muted colour, for example: "Bot activity:
  120 automatic opens and 45 scanner clicks, not counted above. Including bot activity: 380
  opens, 70 clicks." (made-up figures) These totals should match the HireData app.
- **Campaign sent by several automations** (one per branch, survey or segment): a table with one
  row per automation: delivered, read and clicked, each with a bar, the percentage and the count
  of people; the highest rate per column in colour; a total row that counts each person once, with
  a note saying so. Add one extra column when it matters, such as form completions.
- **Campaign sent by one automation**: a timing table of first opens per person, in the buckets
  from queries.md §3, each bucket with count and percentage.
- Two blocks side by side, visibly different:
  - **What the numbers show**: facts only, 4 to 6 bullets.
  - **Our reading and proposal**: interpretation and next steps, labelled as such.
- Footnote: how "read" and "bot activity" are defined, and the data source.

## Page 2 · Follow-up list

- **Clicked**: name, email, which link.
- **Read 3 times or more**: name, email, how often.
- **Bot activity**: every recipient whose clicks were judged to be a scanner, with the reason
  ("4 links in 3 seconds", "typo domain"). On a large campaign give the count and the pattern
  here, and the full list in the CSV.
- One line pointing to the full reader list.

## Page 3 · Clean-up and next send

- **Next scheduled run** of the automation, if any, as a highlighted block. Flag weekends and
  public holidays.
- **Addresses that failed permanently** (bounced, dropped): email and reason. Suggest fixing or
  excluding them in the ATS.
- **Blocked this time**: email and reason, labelled "retry or check". The address may still
  work; do not suggest removing it.
- **Name and address do not seem to match**: email and the name in the ATS, labelled as an
  estimate to check.

## Pages 4 and on · All readers

Table: name, email, times opened, first open (local time). Sorted by times opened, then by first
open. About 22 rows per A4 page.

## CSV attachments

Every per-person CSV has a column **Bot activity** with the reason, or empty for a person. Keep
bot rows in the file, sorted to the bottom, so the totals still add up and nobody has to ask
where they went. Follow-up lists (clickers, repeat readers) use only the empty rows.

## Format

- A4, generous white space, laid out by the template.
- Footer on every page: who the report is for, and the data timestamp ("Data as of ... , local
  time").
- Export to PDF when the environment can; otherwise deliver the HTML. Where neither HTML nor PDF
  can be produced, deliver the same pages as Markdown or plain text, in the same order.
- Names in the report are as they appear in the ATS. Do not "fix" them.
