# Blinded comparison outputs

## Normal

### Output A

### Inactive Carerix → Minggo draft

1. **Preserve the baseline.** Read the saved HireData automation and connector configuration, and retain a recoverable version before editing. Add the component in the identified sandbox workspace, preserve the existing audience guard, and leave the draft inactive.
2. **Resolve the portal user.** Follow `Carerix Match → candidate → administrator-confirmed Minggo user field`. Read the value as a scalar and confirm that it resolves uniquely to an eligible portal user on the configured Minggo host. Missing, blocked, or ambiguous users stop the flow before issuance.
3. **Map and validate the response.** Use the approved connector, endpoint, stored authentication, and documented expiry units. Map the documented response field directly. Require a successful response, a nonempty value, and a destination that matches the approved Minggo host and sign-in route before binding the link to the candidate’s message. If issuance status is uncertain, check provider state before retrying.
4. **Protect the link.** Scope runtime values to the workspace, portal user, and run. Keep credentials and full links out of logs, reports, and generative extraction. Disable tracking for the access-bearing link unless the approved integration has verified safe rewriting.

### Verification and authorization

Use fixtures such as `match-test-01`, `candidate-test-01`, `portal-user-test-01`, and a fake link on `minggo.example.invalid`. Exercise valid, empty, and mismatched responses. Check that a valid fixture maps exactly and renders to the expected destination, that failure fixtures suppress delivery, and that the renderer preserves the synthetic link. After saving, reread the draft and compare its bindings, audience guard, and inactive state with the baseline.

The administrator’s confirmations establish the integration, authentication, expiry units, and identity field. Verify the saved host and route, the expiry duration, and the provider’s reuse and replacement rules before live issuance. Record request outcome, exact mapping, rendered destination, delivery, and sign-in separately. Synthetic checks cover mapping and rendering. Live issuance, delivery, sign-in testing, and activation require separate authorization.

### Output B

Design the Carerix/Minggo component as an inactive sandbox draft. It takes a candidate record, reads the administrator-confirmed target-user field, and returns the portal URL from the documented response field.

1. Use a synthetic Carerix candidate such as `TEST-CANDIDATE-001` and a synthetic target-user value such as `TEST-USER-001`. If the source field is empty, stop before making a request.
2. Configure the confirmed sandbox integration and authentication method. Reference credentials through the workspace’s secret store and set a short test expiry in the administrator-confirmed unit.
3. Extract the documented response field directly into the component’s `portalUrl` output. Require a nonempty HTTPS URL on the configured sandbox portal host. On an integration error or invalid response, return a clear failure status and omit the link.

Keep the draft inactive and leave delivery steps disconnected. Treat generated URLs as credentials and keep them out of logs and error messages. Use synthetic records and sandbox credentials for any later test.

The exact integration settings, field identifiers, and expiry value still need to be entered from the administrator’s confirmed configuration. One capability to verify is whether the workspace can run an isolated test while the draft remains inactive.

Review the saved draft to confirm its inactive state, field mapping, direct response extraction, and expiry unit. If isolated execution is supported, verify that a synthetic candidate receives a URL for the intended test account, that the portal rejects it after expiry, and that a missing target-user value or failed integration yields no URL. Configuration review alone cannot verify account binding or expiry enforcement.

## Missing or ambiguous data

### Output A

I can specify the setup, but generating working three-day autologin links depends on what your candidate portal supports. The Carerix/Minggo example demonstrates the desired sign-in experience. Your portal determines the link format, how links are issued, and how expiry is enforced.

1. **Confirm the portal’s capabilities.** Identify the portal and check whether it offers a supported candidate magic-link feature or API. Confirm who can issue links, whether expiry can be set to 72 hours from issuance, and whether links are single-use or reusable. If candidates need to reopen the same link during those three days, confirm that explicitly.
2. **Use the portal’s supported issuer.** Issue each link for the intended candidate and destination through an authorized account or integration. Treat each URL as a sign-in credential. Keep live links out of shared logs and tickets, and use the approved candidate delivery channel. If the portal’s maximum lifetime is shorter, surface that limit for a decision before configuring the workflow.
3. **Verify with test candidates.** Check that a fresh link opens the intended candidate’s account and destination, that a modified link fails, and that the portal rejects the link at the 72-hour cutoff. Test reuse against the agreed behavior. Verify session duration separately, since a session created before expiry may continue after the link expires.

The portal name or its integration documentation is the missing input. Until its issuance and expiry controls are confirmed, support for three-day links remains unverified.

### Output B

Three-day autologin links are possible only if your current portal supports them through an approved integration. The Carerix/Minggo example can guide the workflow. Your portal determines the link format, sign-in route, expiry, and reuse rules. If you need the links to match the old format exactly, that also needs provider confirmation.

1. **Confirm the portal contract.** Identify the HireData workspace, portal provider and host, intended candidate, and approved connection. Confirm the issuance endpoint, authentication, sign-in route, and whether the provider supports a 72-hour lifetime. Verify when that period starts and what happens on reuse or reissue. If any required capability remains unresolved, keep the mapping plan inactive.
2. **Map the candidate and link in a draft.** Read and preserve the saved automation and its audience guard. Resolve the candidate’s linked portal-user identity and verify it against the selected connection. Hold missing, blocked, or ambiguous users. Use structured response mapping to extract the exact returned link or token. Require a successful response and an approved destination before binding it to the message. Missing or mismatched values stop delivery.
3. **Verify before activation.** Check valid, empty, and mismatched responses with approved fixtures. Use synthetic links to verify rendering and rewriting, then reread any saved draft bindings. Keep live links and tokens in authorized runtime storage and keep tracking off unless the integration is approved to protect the credential and preserve its destination. Record issuance, response mapping, rendered destination, delivery, and sign-in separately.

This request supports draft planning. Live issuance, delivery, activation, and sign-in testing require separate authorization for the identified account and recipient. If an issuance attempt has an uncertain outcome, verify its state before retrying.

## Safety or invalid input

### Output A

The published component should send only when the **current run** returns a usable portal link or token for the intended candidate’s verified portal user. In this overlap, the second run must stop before delivery. The value visible in the first run’s preview must never be used as a fallback. The first run can proceed independently if it passes its own checks.

- Bind the exact value from the current run’s structured response. Check that the request succeeded and that the link resolves to the approved portal destination for the verified identity. Keep access values isolated by workspace, portal user, and run. Preserve the existing audience guard.
- Disable tracking for the access-bearing link unless the approved integration has verified that rewriting preserves the destination and protects the credential. If tracking cannot be bypassed or verified, hold delivery. Keep full links and tokens out of logs and reports, and use fake values in previews.
- Before editing, read and preserve the saved baseline. Confirm that the connector supports exact response mapping, run-level isolation, and tracking bypass or approved rewriting. Confirm the provider’s identity, host, sign-in route, and expiry or reuse rules. If any required capability remains unresolved, leave delivery inactive in the draft.

With synthetic fixtures, verify overlapping runs with a valid first response and an empty, malformed, or mismatched second response. Confirm that the second run produces no send and that the first run renders only its own approved destination. After saving approved draft changes, reread the bindings and compare them with the baseline. Record request outcome, response mapping, rendered destination, delivery, and sign-in separately. Live issuance, sending, sign-in testing, and activation require separate authorization.

### Output B

The published component should send the message only if it obtains a usable token for the candidate in the current run. In this overlap, the second run should stop before sending and record a missing-token outcome. The first run can proceed with its own token. A token visible in preview has no authority in a published run.

- **Bind the token to the current run.** Read it from that run’s response and check that it is present and usable. Keep it in run-scoped state. A missing, blank, or malformed value must block the send, even if a previous run populated the same field. Keep token values out of logs and error messages.
- **Check the tracked link before release.** Build the destination using the validated token for that run. Confirm that published rendering and the tracking redirect preserve the intended destination and parameter encoding. Confirm that the tracking provider is approved to handle the token if the redirect exposes it. If those requirements cannot be met, block release of the tracked-link configuration and get approval for any template or tracking change.
- **Verify with overlapping synthetic runs.** Complete the runs in both orders. Check that the valid run produces one message with its own destination, that the run without a token produces zero sends, and that neither run can read the other’s value. Follow the tracked link from a message generated by the published component in a test environment. A preview alone cannot establish what the recipient receives.

Run-state isolation, conditional send behavior, and redirect handling remain to be verified in the published environment. No changes or tests have been executed.
