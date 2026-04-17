"""Demo: MBHB sky-averaged SNR via PhenomHM."""
import sys
sys.path.insert(0, "/home/ljq/code/proj/lisa-tdi-gen")
from src.mbhb import snr_mbhb

snr = snr_mbhb(m1=1e6, m2=5e5, chi1=0.3, chi2=-0.2, dist_mpc=1e4)
print(f"MBHB SNR = {snr:.1f}")