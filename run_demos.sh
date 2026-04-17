#!/bin/bash
cd /home/ljq/code/proj/lisa-tdi-gen
export PYTHONPATH=/home/ljq/code/proj/lisa-tdi-gen
/home/ljq/miniforge3/bin/conda run -n lisa-gw python examples/demo_noise.py
/home/ljq/miniforge3/bin/conda run -n lisa-gw python examples/demo_emri.py
