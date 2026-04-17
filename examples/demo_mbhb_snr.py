"""Demo: MBHB IMRPhenomXPHM SNR in LISA."""
import sys
sys.path.insert(0, "/home/ljq/code/proj/lisa-tdi-gen")
from src.mbhb import snr_lisa

for dist in [1.0, 3.0, 10.0]:
    snr = snr_lisa(1e6, 5e5, 0.3, -0.2, dist_gpc=dist)
    print(f"dist={dist:.0f} Gpc  SNR={snr:.1f}")
