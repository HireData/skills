# Data quality checks worth reporting

These cost one extra look and are often the most useful page for the client.

- **Failed addresses, split by kind.**
  - Bounced (permanent) and dropped: list them with the reason (`classification`) so they can be
    fixed or excluded in the ATS.
  - Blocked (temporary or policy refusal): list them separately as "retry or check". The address
    may still work; check the reason and the sending domain, and look again after the next send.
- **Name and address that do not match.** When `receiver_name` clearly belongs to a different
  person than the email address (for example `jan@` with the name Petra), a mail that greets by
  first name used the wrong name. This is a judgement, so label it as an estimate and ask the
  client to check. `receiver_name` comes from the ATS, so the fix is in the ATS.
- **Duplicates**: the same person at two addresses, or one shared inbox (`info@`) for several
  contacts.
