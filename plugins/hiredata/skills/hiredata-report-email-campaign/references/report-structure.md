# Report structure

The reference is the first report this skill was built from: a partner campaign to agencies,
six A4 pages, sent to the partner after the campaign. Keep the order; shorten or drop pages for a
small campaign.

## Page 1 · The result

- **Headline as a sentence with the numbers in it**, for example "The mail of 12 March: 66
  readers at 56 agencies, 2 clicked through". Not "Campaign report".
- One line of context: who sent what, when, through which automation, and who is left out
  (internal and test addresses).
- **Four number tiles**: Sent, Delivered (with % of sent), Read (with % of delivered and the
  number of organisations), Clicked (with % of delivered). Read and Clicked are people only.
- **Bot activity line** directly under the tiles, in a muted colour, for example: "Bot activity:
  400 automatic opens and 417 scanner clicks, not counted above. Including bot activity: 1,229
  opens, 537 clicks." These totals should match the HireData app.
- **Funnel bar** from delivered to read to clicked, with the bot share of opens and clicks as a
  hatched or grey extension of the read and clicked bars, labelled "Bot activity".
- **Timing chart**: first open per person, in the buckets from queries.md §3.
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
- **Addresses that do not work**: email and reason. Suggest fixing or excluding them in the ATS.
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

- A4, generous white space, one accent colour for "read" and a second for "clicked".
- Footer on every page: who the report is for, and the data timestamp ("Data as of ... , local
  time").
- Export to PDF when the environment can; otherwise deliver the HTML or the platform's report
  format.
- Names in the report are as they appear in the ATS. Do not "fix" them.
