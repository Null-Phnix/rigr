# Rigr

**Agent evaluation for teams that can't afford to be wrong.**

Rigr runs your AI agent on saved test cases and checks each field of the output against the answer you expect. Open source, MIT.

```bash
pip install rigr
rigr init
rigr test --agent my_agent.run
```

## Who this is for

You have an AI agent. Every model update, prompt change, or retrieval tweak can break it. You need more than "looks good to me."

## What works today

1. **Test cases in JSON.** Each case is an input and the output you expect. You keep them in your repository and review them like code.
2. **Run them.** `rigr test` calls your agent function on each case and compares each field. A field passes when it is exactly equal. A field you did not expect counts as a fail.
3. **Reports.** `--format json` and `--format markdown` give per-field accuracy and the result of each case.
4. **Exit code.** `rigr test` exits with 1 when a field fails, so CI can block a change.

## Not built yet

- `rigr freeze` and `rigr compare` print a hint and write nothing. The baseline code is in `rigr/freeze.py`, but no command saves a baseline.
- Scoring is exact match only.
- The terminal report prints its table as a raw object. Use `--format markdown` for now.
- `rigr init` writes `rigr.yaml`, but no command reads it yet. The file holds JSON.

## Example: a support-ticket triage agent

[`examples/ticket_triage`](examples/ticket_triage) has a small agent that routes support tickets to a queue and sets a priority, plus four test cases. The agent is rule based so it runs offline. A model-backed agent plugs in the same way: one function that takes a dict and returns a dict.

```bash
cd examples/ticket_triage
rigr test --agent triage_agent.run --format markdown
```

## Sample output

This is real output from the command above. One case fails on purpose: the ticket mentions both a crash and a refund, and the agent sends it to billing. Rigr shows which field broke and exits with code 1, so CI would block the change.

````text
Running 4 test cases...
# Rigr Eval Report

**Run:** `6c30c951aba6` | **Date:** 2026-12-04T18:04:27

| Metric | Value |
|---|---|
| Cases | 3/4 |
| Fields | 7/8 (87.5%) |
| Duration | 0ms |

## Per-Field Accuracy
| Field | Correct | Total | % | Changed |
|---|---|---|---|---|
| priority | 4 | 4 | 100% | - |
| queue | 3 | 4 | 75% | - |

## Case Details
- ✅ **double_charge** (0ms)
- ✅ **site_down** (0ms)
- ✅ **password_reset** (0ms)
- ❌ **refund_after_crash** (0ms)
  - `queue`: expected `engineering`, got `billing`
````

## Quickstart

```bash
pip install rigr
rigr init                         # Creates rigr.yaml and test_cases/example.json
rigr test --agent my_agent.run    # Calls run() in my_agent.py on each case
```

Your agent is one Python function. It takes a dict and returns a dict.

## License

MIT. See [LICENSE](LICENSE).
