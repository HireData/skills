# Carerix proposal wiring

Inspect the stage field and option values on the triggering Match. Resolve the candidate through the Match's candidate relationship and the recipient through the Vacancy's agreed contact relationship. Verify these in the destination step context, including email and name.

Discover Attachment lookup and available output fields for the selected connection. Set candidate ownership and CV type as mandatory conditions. Type IDs are tenant-specific and MIME alone cannot identify a CV. A lookup that returns one result does not prove uniqueness or newest-first ordering. Inspect result and error semantics independently.

Use the storage-backed file output as the email attachment where supported, rather than as a body field. Check that the verified file is readable by the sender and that an empty token cannot silently produce an attachment-free message on the required-file route.
