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

## Quickstart

```bash
pip install rigr
rigr init                         # Creates rigr.yaml and test_cases/example.json
rigr test --agent my_agent.run    # Calls run() in my_agent.py on each case
```

Your agent is one Python function. It takes a dict and returns a dict.

## License

MIT. See [LICENSE](LICENSE).
