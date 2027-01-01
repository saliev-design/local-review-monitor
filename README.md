# Local Review Monitor

A small, self-hosted review-monitoring utility for Russian-language business review pages. It connects to a browser session that the operator has authorized, detects page-text changes, filters common interface-only changes, and requests a reply draft from a local Ollama model. Optional Hermes notifications send drafts to Telegram for human review; the tool never publishes replies.

## Quick start

Requirements: Python 3.10+, Playwright, a running Ollama instance and a compatible locally running model. For notifications, configure Hermes with your own Telegram integration. Only use browser sessions and accounts you are authorized to access; comply with each platform's terms. The example uses 2GIS and Yandex Business; their pages may change.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdir -p ~/.local/share/review-monitor
cp config.example.json ~/.local/share/review-monitor/config.json
# Edit the copy: add your own authorized review URLs, names and local CDP endpoints.
python social_monitor.py --check-config
python social_monitor.py --once
```

The example URLs are deliberately invalid. Start the authorized Chromium profiles manually with local remote debugging endpoints (bind them to loopback; never expose CDP publicly). Sign in yourself. The monitor opens and closes its own page in each existing browser session. Keep profiles and authentication material out of this repository.

The default mode is a dry run: no Telegram sends or persistent state updates. Run `python social_monitor.py` continuously to test baseline and later changes in memory. To enable state and draft notifications, set `REVIEW_MONITOR_TELEGRAM_RECIPIENT` locally and run `python social_monitor.py --notify`. The first poll establishes a baseline. No mechanism for publishing to review sites is provided.

Configuration: `REVIEW_MONITOR_HOME` overrides the state directory; `REVIEW_MONITOR_CONFIG` overrides the config path; `HERMES_BIN` overrides the Hermes executable. Set the model and Ollama endpoint in your local config. Keep endpoints and recipient data private; Ollama receives page text, so prefer a trusted local endpoint.

Optional Linux user service: edit the example `social-monitor.service` to match your local install path and put any secrets in a local environment file. Test manually before enabling it.

## Tests

```bash
python -m unittest discover -s tests -v
```

Heuristic filtering and model drafts are not guarantees of correctness. Review drafts manually; don't send private customer data to untrusted services. See [SECURITY.md](SECURITY.md).
