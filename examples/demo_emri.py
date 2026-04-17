"""Demo: EMRI AAK waveform via FastEMRIWaveforms (FEW).

NOTE: FastEMRIWaveforms is not installed in this environment.
The installed 'FEW' package (v0.0.51) is an unrelated package.
Install: pip install fastemriwaveforms
"""
import numpy as np

T = 0.5  # years
dt = 10.0  # seconds

try:
    from few.waveforms import GenerateEMRIWaveform
    wave = GenerateEMRIWaveform("AAKWaveform", use_gpu=False)
    h = wave(
        1e6, 10.0, 0.9, 12.0, 0.3, 0.5,
        np.cos(0.5), 0.0, 0.0, 0.0,
        1.0, 0.5, 1.5, 0.3, 1.2,
        T=T, dt=dt,
    )
    print(f"EMRI AAK: {len(h)} samples, max|h|={np.max(np.abs(h)):.3e}")
except ImportError as e:
    print(f"SKIPPED: FastEMRIWaveforms not available: |e|")