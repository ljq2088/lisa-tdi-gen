"""Demo: MBHB TDI-A waveform via BBHx.

NOTE: bbhx 1.2.3 Cython extensions were compiled against numpy <2.0.
Running with numpy >=2.0 raises TypeError in response.PYX.
Fix: rebuild bbhx from source against numpy 2.x.
"""
import numpy as np
from bbhx.waveformbuild import BBHWaveformFD
from bbhx.utils.constants import YRSID_SI, PC_SI
from lisatools.detector import EqualArmlengthOrbits

orbits = EqualArmlengthOrbits()
orbits.configure(linear_interp_setup=True)

wave_gen = BBHWaveformFD(
    amp_phase_kwargs=dict(run_phenomd=False),
    response_kwargs=dict(orbits=orbits),
)

freqs = np.logspace(-4, 0, 10000)

try:
    # m1, m2, chi1z, chi2z, dist [m], phi_ref, f_ref, inc, lam, beta, psi, t_ref
    A = wave_gen(
        1e6, 5e5, 0.3, -0.2, 18e3 * PC_SI * 1e6, 0.5, 0.0, 1.1, 2.3, 0.4, 0.8, 0.8 * YRSID_SI,
        freqs=freqs, length=1024, fill=True, squeeze=True, direct=False,
    )[0]
    print(f"MBHB TDI-A: {len(A)} freq bins, max|A|={np.max(np.abs(A)):.3e}")
except TypeError as e:
    print(f"SKIPPED: bbhx Cython/numpy compat error (numpy 2.x vs compiled ext): {e}")