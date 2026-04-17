import numpy as np
from bbhx.waveforms.phenomhm import PhenomHMAmpPhase
from bbhx.utils.constants import PC_SI, YRSID_SI
from lisatools.sensitivity import get_sensitivity


def snr_mbhb(m1, m2, chi1, chi2, dist_mpc, phi_ref=0.0, f_ref=0.0, N_f=1024):
    """Sky-averaged matched-filter SNR for MBHB in LISA using PhenomHM."""
    phenomhm = PhenomHMAmpPhase(force_backend="cpu", run_phenomd=False)
    dist_si = dist_mpc * 1e6 * PC_SI
    phenomhm(m1, m2, chi1, chi2, dist_si, phi_ref, f_ref, 0.8 * YRSID_SI, N_f)
    # shapes: (1, n_modes, N_f)
    freqs = phenomhm.freqs_shaped[0, 0]   # (N_f,) 鈥?same grid for all modes
    amp   = phenomhm.amp[0]               # (n_modes, N_f)
    phase = phenomhm.phase[0]             # (n_modes, N_f)
    # sum modes coherently into h+
    hp = np.sum(amp * np.exp(1j * phase), axis=0)  # (N_f,)
    psd = get_sensitivity(freqs, sens_fn="LISASens", return_type="PSD")
    df = np.diff(freqs)
    df = np.append(df, df[-1])
    # sky-averaged factor 4/5
    snr2 = (4.0 / 5.0) * 4.0 * np.sum(np.abs(hp)**2 / psd * df)
    return float(np.sqrt(snr2))