# Supply Chain Control Tower: Prototype Goals

## Purpose

Learn by building a small, running prototype, not a perfect production system. The long-term vision is an agentic AI supply chain control tower; this prototype takes one thin slice end to end, tests it, and only then moves on.

Accepted up front: the workflow won't be optimal and some tests will be forgotten. That is fine. The goal is a running app that, given an email, produces a clear outcome (pass, fail, what to do next), and a repeatable loop for improving it.

## Context (HLD)

- **External signals** (weather, commodity prices, Twitter, delivery delays) reach the control tower.
- **Agentic AI Supply Chain Control Tower** reads, understands, and reacts to signals.
- **SAP** (stock, suppliers, deliveries) is the enterprise system of record.

## Scope

1. **Scenario 1: Supplier Shipment Delay Notices** (`supplier_shipment_delay_notice`)
   - **Part 1: Process the email** (this prototype starts here)
   - Later parts: situation analysis and red/amber/green decision, then warehouse/production notification
2. **Scenario 2 (next, only after Scenario 1 works):** the red/amber/green analysis
   - Red: one run of stock or less; Amber: two runs; Green: three or more
   - Inputs come from SAP-style lookups (product and inventory level, downstream warehouse, time until stock runs out)

## Part 1 flow

```
Email lands -> related to a shipment delay?
  no  -> Ignore
  yes -> duplicate?
           yes -> Ignore
           no  -> set daily buyer reminder until alert closed
                  -> extract shipment #, products, new date
                  -> ambiguous?
                       yes -> email and flag to warehouse and production -> End
                       no  -> pass info to "Analyse situation"
```

Every branch writes to an audit log.

## Which steps need an LLM

| Step | Nature | LLM? |
|---|---|---|
| Related to a shipment delay? | Fuzzy language classification | Probably, or a cheap classifier |
| Extract shipment #, products, new date | Fuzzy extraction into a fixed schema | Yes |
| Is it ambiguous? | Rules over extracted fields | No, plain code |
| Is it a duplicate? | Lookup against prior alerts | No, plain code (maybe fuzzy matching) |

Consequence: ambiguity becomes a deterministic function over structured output, which can be unit tested. The LLM only has to extract faithfully. Put a cheap relevance gate first so expensive steps don't run on every email.

## Rules to settle (open decisions)

- **Duplicate vs. update.** Same shipment and same new date is a duplicate. Same shipment with a different date is an update and supersedes the open alert. Duplicate detection works best after extraction.
- **Reminder timing.** Setting the reminder before extraction creates reminders for emails nobody has understood. Consider setting it after the ambiguity check.
- **Ambiguous path owner.** Who resolves an ambiguous email (the buyer, who can ask the supplier?) and what closes that loop?
- **Relevance boundary.** Decide whether early shipments, partial shipments, cancellations, tracking confirmations, and passing mentions of delays count as "related".
- **Messy emails.** Define behavior for multiple shipments in one email, details only in an attachment, forwarded chains, and non-English text.
- **Delay normalization.** Convert "two weeks" and "until Nov 9" to a concrete date using the email's received date. "A few days" and "soon" are ambiguous by definition.
- **Prompt injection.** Supplier emails are untrusted. The extractor only extracts and never follows instructions inside an email.

### Ambiguity rules

See the file **Rules.MD**.

## Keeping the prototype honest

1. **Define "done" for the slice up front.** Any email ends in a clear outcome: ignored, duplicate, escalated, or passed on with extracted fields.
2. **Make the output observable.** Each run prints what it decided and why (relevant? duplicate? extracted fields? which ambiguity rule fired?). Reading these traces is how you learn; they double as the audit trail.
3. **Stub the edges.** Read emails from a folder of text files. Keep reminders and "email and flag" as printed messages. Real integrations come later without changing the logic.
4. **Add tests when something surprises you.** Turn every unexpected result into a test case. The set grows from real failures.
5. **Keep part 1's output stable.** Use a fixed record shape (shipment #, products, new date, ambiguity flag) so the next scenario doesn't care how part 1 is implemented, and models or prompts can be swapped with the tests re-run.
6. **Don't skip tests because it's a prototype.** Even a dozen emails with expected outcomes teach more than eyeballing runs.

## Test case shape

Input: email body, subject, sender, received date, and existing alert state (for dedupe).

Expected output:

```
relevant: bool
duplicate_or_update: new | duplicate | update
extracted: {shipment_id, products[], new_date}
ambiguous: bool + which rule failed
route: ignore | reminder+analyse | reminder+escalate
```

Grading: exact match on structured fields; no LLM judge needed for this part.

Error costs are asymmetric. A missed delay email can cause a stockout; a false alarm costs a few minutes. Weight recall on relevance above precision, and when unsure, escalate rather than ignore.

### Starter test groups (15-20 emails)

- Clear, unambiguous delays (shipment # and products variants)
- One case per ambiguity rule failing
- Near-miss non-delay emails (early shipment, tracking confirmation, newsletter)
- Duplicate and update pairs
- Messy ones (multi-shipment, attachment-only, forwarded chain, non-English)
- Prompt-injection attempt

## Working loop

1. Write the rules.
2. Write the test emails and expected outputs.
3. Run the simplest version (prompt plus a default model).
4. Read the failures and traces.
5. Add complexity (RAG, tools, a different model) only where a measured failure demands it.
6. Re-run all tests after every change.
7. Move to Scenario 2 only when Scenario 1 runs end to end.
