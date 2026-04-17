import numpy as np
from few.waveform import GenerateEMRIWaveform
from fastlisaresponse import ResponseWrapper
from lisatools.detector import EqualArmlengthOrbits


def emri_tdi_a(M, mu, a, p0, e0, x0, dist, qS, phiS, qK, phiK,
               Phi_phi0, Phi_theta0, Phi_r0, T, dt, model="Pn5AAKWaveform"):
    wave_gen = GenerateEMRIWaveform(model)
    resp = ResponseWrapper(
        wave_gen, T, dt,
        index_lambda=8, index_beta=7,
        t0=10000.0,
        flip_hx=True,
        remove_sky_coords=False,
        is_ecliptic_latitude=True,
        remove_garbage=True,
        orbits=EqualArmlengthOrbits(),
    )
    A, E, Tch = resp(M, mu, a, p0, e0, x0, dist, qS, phiS, qK, phiK,
                     Phi_phi0=Phi_phi0, Phi_theta0=Phi_theta0, Phi_r0=Phi_r0)
    N = len(A)
    return np.arange(N) * dt, np.real(A)
