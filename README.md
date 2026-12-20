# YGIDORP Risk Harness

Sanitised, public companion to a private systematic-trading research system.
This repo contains only generic, non-proprietary building blocks:

- **Risk maths** (`src/risk.py`) — position sizing from account equity, risk
  fraction, entry/stop distance and contract size; R-multiple and
  drawdown-floor calculations.
- **Regression test harness** (`tests/`) — fixture-based checks that pin
  expected outputs so changes are tested against a baseline before use.
- **Generic indicator logic** (`src/indicators.py`) — textbook ATR and
  swing-point detection with no proprietary strategy parameters.

No strategy playbook, credentials, account data, or live-trading code lives
here. Nothing in this repo places orders.

## Run the tests

```bash
python -m pytest tests/ -q
```

## Licence

MIT
