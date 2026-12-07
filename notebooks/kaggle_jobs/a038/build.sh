#!/bin/bash
# Rebuild the flat Kaggle dataset for A-038 plates from the repo (run from the repo root).
set -e
D=notebooks/kaggle_jobs/a038/dataset
cp lib/sets.py lib/sets38.py episodes/A-038-ghost-army/plates.py $D/
