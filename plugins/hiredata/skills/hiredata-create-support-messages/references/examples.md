# Support message examples

Use the smallest format that preserves the ask. The examples below use fictional workspaces and links.

## One status question

> **Example Staffing · Candidate reminder**
>
> Could you confirm whether the reminder update is active in the test workspace? We want to test it before enabling it in production. [Automation](https://example.com/automations/reminder)

## Incident with two independent requests

The source notes say that monthly vacancy copies work after removing two fields. The first field can be written but is unavailable to read in the trigger. The second is available but the create step rejects its value. The customer needs both fields copied. There is one example run for the second field.

> **Example Staffing · Two fields missing in the monthly vacancy copy**
>
> Can you check these two items or suggest a workaround? The copy runs with both fields removed, but the customer needs both in the new vacancy.
>
> 1. **Office postcode** can be written, but the publication trigger does not return it. Can you make it readable there?
> 2. **Contract category** is visible, but the create step rejects its value. Can you check why and confirm what it accepts? [Example run (12345)](https://example.com/runs/12345)

The first request is about reading a field. The second is about writing a value that has already been read. The message keeps their evidence separate.

## General error without a usable example

When the only input is “I keep seeing server errors in several apps”, ask for a single occurrence with the app, action and approximate time. Accept a relevant run link as an alternative. A possible cause and the number of affected customers can be established later.
