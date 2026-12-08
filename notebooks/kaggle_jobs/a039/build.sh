#!/bin/bash
# Rebuild the flat Kaggle dataset for A-039 plates from the repo (run from the repo root).
set -e
D=notebooks/kaggle_jobs/a039/dataset
cp lib/sets.py lib/sets36.py lib/sets39.py episodes/A-039-fake-town/plates.py $D/
