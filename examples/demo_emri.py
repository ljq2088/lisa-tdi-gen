"""Demo: EMRI Pn5AAK TDI-A waveform."""
import numpy as np
import sys; sys.path.insert(0, "/home/ljq/code/proj/lisa-tdi-gen")
from src.waveform import emri_tdi_a

t, hA = emri_tdi_a(
    M=1e6, mu=10.0, a=0.9, p0=12.0, e0=0.3, x0=1.0,
    dist=1.0, qS=0.5, phiS=1.5, qK=0.3, phiK=1.2,
    Phi_phi0=0.0, Phi_theta0=0.0, Phi_r0=0.0,
    T=0.1, dt=10.0,
)
print(f"EMRI TDI-A: N={len(t)}, max|hA|={np.max(np.abs(hA)):.3e}")
