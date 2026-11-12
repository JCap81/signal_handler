# Supply Chain Control Tower (learning prototype)

A small prototype built to learn how to build an AI application with evals in mind from the start. It is not a production system.

The long-term idea is an AI "control tower" that reads external signals (weather, commodity prices, social media, supplier delivery delays), understands them, and reacts. This repo takes one thin slice of that and builds it end to end.

All data and documents in this repo are fictitious and made up for the prototype.

## Current scope

**Scenario 1: supplier shipment delay notices**
- Part 1: process the incoming email (is it from a supplier, is it about a delay, extract shipment, part and new date, apply the rules, decide: ignore, pass to analysis, or escalate)

**Next:** Scenario 2, the red/amber/green stock coverage analysis.

## Approach

- Write the rules and the tests before the code.
- If a decision can be made deterministically from data, use code. If it needs reading comprehension, use the LLM.
- Control flow stays in code (a workflow, not an agent) for now.
- Start with the simplest version, read the failures, and add complexity only where a measured failure demands it.

## Files

- `PROTOTYPE_GOALS.md`: goals, the part 1 flow, which steps use an LLM, and the test strategy
- `RULES.md`: the rules that decide how an email is handled

More will be added as the prototype grows (synthetic data, test emails, prompt, code).

## Status

Early. Rules and test plan are written; the prompt, code and tests are not yet built.

## Configuration

Secrets such as API keys go in a local `.env` file at the root of the repo. It is listed in `.gitignore` and must never be committed. Copy `.env.example` to `.env` and fill in your own values.

## License

MIT, see `LICENSE`.
