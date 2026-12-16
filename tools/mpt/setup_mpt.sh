#!/bin/bash
# Restore MoneyPrinterTurbo (MIT, https://github.com/harry0703/MoneyPrinterTurbo) OUTSIDE the repo, in its own venv.
# Evaluated 16 Dec 2026: NOT used for final videos (see docs/moneyprinterturbo_eval.md). Optional tool only.
set -e
DIR="${1:-$HOME/ext/mpt}"
[ -d "$DIR" ] || git clone -q --depth 1 https://github.com/harry0703/MoneyPrinterTurbo.git "$DIR"
cd "$DIR"
command -v uv >/dev/null || pip install -q uv
[ -d .venv ] || uv venv -q .venv --python 3.11
uv pip install -q --python .venv/bin/python -r requirements.txt
[ -f config.toml ] || cp config.example.toml config.toml   # never write keys into it; tools/mpt/mpt_run.py injects them in memory
echo "MPT ready in $DIR. Run from there: SSL_CERT_FILE=/root/.ccr/ca-bundle.crt .venv/bin/python <repo>/tools/mpt/mpt_run.py --help"
