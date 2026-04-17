import numpy as np
from bbhx.waveformbuild import BBHWaveformFD
from fastlisaresponse import ResponseWrapper


def mbhb_tdi_a(m1, m2, chi1, chi2, dist, inc, phi_ref, lam, beta, psi, t_ref,
               T, dt):
    N = int(T / dt)
    t = np.arange(N) * dt
    wave_gen = BBHWaveformFD(amp_phase_kwargs=dict(run_phenomd=False))
    resp = ResponseWrapper(
        wave_gen, T, dt,
        index_lambda=7, index_beta=8, t0=t_ref,
        flip_hx=True, use_gpu=False, remove_sky_coords=True,
        is_ecliptic_latitude=True, remove_garbage=True,
    )
    params = np.array([m1, m2, chi1, chi2, dist, phi_ref, inc, lam, beta, psi, t_ref])
    A, E, T_ch = resp(params)
    t_out = np.arange(len(A)) * dt
    return t_out, np.real(A)
