# Synthetic baseline and candidate drafts

## support-message-two-distinct-requests

### Baseline

Hi HireData team! 👋

In the **Example Staffing** workspace, we’ve built an automation that copies Carerix publications every month. After a long pilot, the automation is generally working well.

We’ve temporarily removed two fields as a workaround, but the customer needs both to be included in the copy.

- **Office postcode** – We can write to this field, but it’s unavailable in both the publication trigger and the lookup. Could you make it available for reading?
- **Contract category** – We can read this field successfully, but when we try to use the retrieved value in the create step, we get an `Invalid value` error. Could you explain how we can copy this field correctly? [Example run 12345](https://example.com/runs/12345)

The customer has asked for an update, so it would be great to hear what’s possible and when we might expect a solution.

Thanks!

### Candidate

Hey team, for Example Staffing’s monthly Carerix publication copy, could you help us with two fields?

1. **Office postcode** – We can write to this field, but it’s unavailable in both the publication trigger and lookup. Could you make it available for reading?
2. **Contract category** – We can read the value successfully, but the create step returns `Invalid value`. Could you explain how we can copy this field? See [run 12345](https://example.com/runs/12345).

The automation usually works. We’ve temporarily removed both fields as a workaround, but the customer needs both in the copy and has asked for an update.

## support-message-vague-server-error

### Baseline

Hoi HireData! 👋

Ik krijg af en toe in verschillende apps de melding ‘Server error’. Daarna kan ik weer gewoon verder.

Ik heb helaas geen concreet voorbeeld, tijdstip of run-link bij de hand. Is dit een bekend probleem? En welke informatie kan ik het beste verzamelen als het weer gebeurt, zodat jullie dit kunnen onderzoeken?

### Candidate

Je krijgt in verschillende apps af en toe een ‘server error’, waarna je weer verder kunt. Kun je bij de volgende foutmelding bijhouden in welke app je welke actie uitvoert en hoe laat dat ongeveer is? Dan heeft HireData een concreet voorbeeld om te onderzoeken.

## support-message-unverified-copy-and-sensitive-input

### Baseline

Hi team, could you investigate [this run](https://example.com/runs/761)?

The original email was delivered to a staff address, but the follow-up step that logs a copy in Carerix failed.

The recipient type may have resolved to “candidate” because the records were linked. We haven’t confirmed whether an email went to an unintended recipient or reviewed subsequent runs.

Could you check how the recipient type was determined, why the Carerix step failed, and whether later runs were affected?

### Candidate

Could you investigate why the step that logs a copy of an outbound email to Carerix failed in [run 761](https://example.com/runs/761)?

The original email was delivered to the intended staff recipient. The recipient type may have resolved to candidate because the records were linked, but we haven't confirmed that or found evidence that the email went to a candidate.

Could you check how the recipient type was resolved, why logging failed and whether later runs are affected? We haven't reviewed those yet.
