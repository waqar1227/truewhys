#!/bin/bash
# A-040 (candle smoke, Style R objects only): build the flat Kaggle dataset + kernel dirs from the repo (run from the repo root).
# usage: notebooks/kaggle_jobs/a040/build.sh '<job json>'   e.g. '{"w":1080,"h":1920,"samples":128,"step":1,"mblur":true,"shots":null}'
# then: K="/opt/c3d/bin/python tools/kaggle_px.py"; $K datasets create|version -p /tmp/kds_a040 ...; (confirm ready) $K kernels push -p /tmp/kk_a040 --accelerator NvidiaTeslaT4
set -e; ID=a040; EP=episodes/A-040-candle-smoke; JOB=${1:-'{"w":1080,"h":1920,"samples":128,"step":1,"mblur":true,"shots":null}'}
D=/tmp/kds_$ID; KD=/tmp/kk_$ID; rm -rf $D $KD; mkdir -p $D $KD
cp lib/style_r/sr_*.py lib/camera.py $EP/scene.py $EP/shots.json $D/; echo "$JOB" > $D/job.json
echo "{\"title\": \"truewhys-ep-$ID\", \"id\": \"anam318/truewhys-ep-$ID\", \"licenses\": [{\"name\": \"CC0-1.0\"}]}" > $D/dataset-metadata.json
cp notebooks/kaggle_jobs/style_r/render.py $KD/render.py
echo "{\"id\": \"anam318/truewhys-render-$ID\", \"title\": \"truewhys-render-$ID\", \"code_file\": \"render.py\", \"language\": \"python\", \"kernel_type\": \"script\", \"is_private\": true, \"enable_gpu\": true, \"enable_internet\": true, \"dataset_sources\": [\"anam318/truewhys-ep-$ID\"], \"competition_sources\": [], \"kernel_sources\": []}" > $KD/kernel-metadata.json
echo "built $D and $KD"
