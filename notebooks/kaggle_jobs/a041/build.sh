#!/bin/bash
# Rebuild the flat Kaggle dataset for A-041 plates from the repo (run from the repo root).
set -e
D=notebooks/kaggle_jobs/a041/dataset
cp lib/sets.py lib/sets36.py lib/sets41.py episodes/A-041-rat-tails/plates.py $D/
