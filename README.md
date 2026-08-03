# Prompt Evaluation Framework

Run deterministic prompt regression suites from JSONL. Every case contains `id`, `actual`, `expected`, and an `assertion`: `exact`, `contains`, or `json_keys`.

```bash
prompt-evaluation-framework cases.jsonl --output prompt-report.json
pytest
```
