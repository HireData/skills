---
name: hiredata-create-portal-links
description: "Configure or diagnose candidate-specific portal links through an authorized provider integration, with evidence for identity mapping, response validation, delivery and sign-in. Use for approved portal link provisioning and delivery troubleshooting."
---

# Create candidate portal links

Use this workflow only for the identified workspace, candidate and approved portal integration. Read the existing automation and connector capabilities through HireData MCP. Preserve its baseline. The portal provider owns authentication and link validity. Verify the provider-approved endpoint, authentication, account features, route and expiry or reuse rules through the customer's current approved documentation or provider contact. If the production contract is unresolved, deliver an inactive mapping plan with the gap identified.

## Configure the draft

1. Resolve the intended candidate and the distinct user identity expected by the portal. Verify the resolved identity and host against the selected provider connection. Hold missing, blocked or ambiguous users. Use the provider-approved integration and credential storage. For Carerix and Minggo, see [portal identity mapping](references/carerix.md).
2. Use supported structured-response mapping to obtain the exact returned link or token. Validate the successful response and the intended portal destination against the approved contract before binding the result to the candidate's message. A missing or mismatched value stops the send. If exact extraction cannot be verified, leave delivery inactive.
3. Keep tokens, full sign-in links and evidence that could expose them within authorized runtime storage. Avoid passing them to a generative extraction step, publishing them in reports, or logging them in test artifacts. Verify rendering and link rewriting with synthetic values. Disable tracking for access-bearing links unless an approved integration has established that it preserves the intended destination and protects the credential. Keep token handling isolated by workspace, portal user and run. Preserve any existing audience guard.
4. For an uncertain request, verify issuance state before repeating it. Reuse, expiry, replacement and invalidation depend on the provider. A support or configuration request does not authorize issuing a token, running a live login test, activating the automation or sending a message.

## Verify and hand over

Save only approved draft changes and reread the portal, identity and message bindings. Record request outcome, exact response mapping, rendered destination, delivery and sign-in as separate evidence levels. Use synthetic values for previews. A controlled live test requires separate authorization for the identified account and recipient.
