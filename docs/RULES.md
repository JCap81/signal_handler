# Supply Chain Control Tower: Email Content - LLM Rules

## Terms
- open / active shipment: shipments.status == "open"
- shipment's current date: shipments.current_date (starts equal to original_date;
  replaced by the new date when a delay is accepted)
- supplier contact: supplier_contacts.email (exact match, lowercased)
- valid shipment number: matches SHP-YYYY-NNNNN and exists in shipments
- valid part reference: part_no or product in parts

## Rules

### Rule 01: Not from a supplier
If the email sender is not a contact of a supplier, mark it as not related
to a shipment (outcome: ignore). This supersedes all other rules.

### Rule 02: from a supplier but not about a shipment delay: ignore

### Rule 03: A single shipment number and delay
All of the following must hold:
- The subject or body contains a valid shipment number.
- That shipment's status is open.
- The subject or body contains a valid delay or a valid new date
  (later than the shipment's current date).
Outcome: pass_to_analysis

### Rule 04: One part and delay
All of the following must hold:
- The subject or body contains a valid part reference.
- The subject or body contains a valid delay or a valid new date
  (later than the candidate shipment's current date).
A part is valid when a part number or product name matches AND it is
attached to a candidate shipment.
Candidate shipments:
- Start with all active shipments that contain the part.
- If the sender resolves to a supplier, keep only that supplier's shipments.
- Exactly one candidate shipment must remain.
Outcome: pass_to_analysis

### Rule 05: Multiple shipments and delays
If a single delay applies to all shipments, use it for each; otherwise match
each delay to its shipment. Split into single shipments and apply Rule 03
to each.

### Rule 06: Multiple parts and delays
If a single delay applies to all parts, use it for each; otherwise match
each delay to its part. Split into single parts and apply Rule 04 to each.

### Rule 07: Escalate
Anything that doesn't satisfy a rule is ambiguous (outcome: escalate).
