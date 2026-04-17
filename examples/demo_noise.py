"""Demo: LISA TDI-A noise generation."""
import numpy as np
import sys; sys.path.insert(0, "/home/ljq/code/proj/lisa-tdi-gen")
from src.noise import lisa_noise_td

for ch in ["A", "E", "T"]:
    t, n = lisa_noise_td(3600.0, 5.0, channel=ch, seed=42)
    print(f"Channel {ch}: N={len(t)}, RMS={n.std():.3e}")
