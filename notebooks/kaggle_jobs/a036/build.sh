#!/bin/bash
# Rebuild the flat Kaggle dataset for A-036 plates from the repo (run from the repo root).
set -e
D=notebooks/kaggle_jobs/a036/dataset
cp lib/sets.py lib/sets36.py episodes/A-036-knuckle-test/plates.py $D/
