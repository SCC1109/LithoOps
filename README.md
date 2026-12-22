# LithoOps | Equipment startup diagnostics
**In progress** · Python 3.9+ · No dependencies · Synthetic service only

An upgrade leaves EQ-01 unable to start. Can a configuration change alone restore service? Run from this folder on Linux or macOS.

```sh
python3 lab.py
grep ERROR run/*.log
cat run/incident.md
python3 -m unittest -v
```

| Trial | Service | Schema | Expected evidence |
|---|---|---|---|
| Baseline | v2 | 2 | READY |
| Regression | v2 | 1 | CONFIG_SCHEMA, exit 2 |
| Recovery | v2 | 2 | READY |

Each trial launches a separate Python process. The probe checks exit status, a readiness message and error lines. The demo rewrites its output in run/ and returns zero only when the expected failure and recovery are observed.

**Try it** — Copy run/regression.json to trial.json. Run `python3 lab.py --start trial.json`, change schema to 2 and retry. Change mode to "other" to see a different failure.

This checks startup only. A real deployment also needs ongoing health checks. Next step: measure startup time and detect hangs.
