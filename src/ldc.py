"""LDC-convention MBHB TDI generation and SNR."""
import numpy as np
from .mbhb import mbhb_hphc_fd
from .noise import lisa_noise_td
from lisatools.sensitivity import get_sensitivity


_CHANNEL_SENS = {"A": "A1TDISens", "E": "E1TDISens", "T": "T1TDISens"}


def ldc_snr(params, channel="A"):
    """Matched-filter SNR using LDC/lisatools sensitivity."""
    p = params
    freqs, hp, hc = mbhb_hphc_fd(
        p["m1"], p["m2"], p.get("chi1z", 0.0), p.get("chi2z", 0.0),
        p["dist_gpc"], p.get("inc", 1.0), p.get("phi_ref", 0.0),
    )
    h2 = np.abs(hp)**2 + np.abs(hc)**2
    psd = get_sensitivity(freqs, sens_fn="LISASens", return_type="PSD")
    snr2 = 4.0 * (1.0/5.0) * np.trapz(h2 / psd, freqs)
    return float(np.sqrt(snr2))


def ldc_generate_mbhb(params, T, dt, channel="A"):
    """Generate MBHB signal + LISA noise in time domain (LDC convention).

    Returns (t, signal, noise, data) arrays of length T/dt.
    """
    from .waveform import emri_tdi_a  # reuse TDI machinery via noise module
    p = params
    N = int(T / dt)
    t = np.arange(N) * dt

    # FD waveform → IFFT to time domain (zero-padded to N)
    freqs, hp, hc = mbhb_hphc_fd(
        p["m1"], p["m2"], p.get("chi1z", 0.0), p.get("chi2z", 0.0),
        p["dist_gpc"], p.get("inc", 1.0), p.get("phi_ref", 0.0),
        df=1.0/T,
    )
    # Build full one-sided spectrum on [0, 1/(2dt)] grid
    f_full = np.fft.rfftfreq(N, d=dt)
    hp_full = np.zeros(len(f_full), dtype=complex)
    hc_full = np.zeros(len(f_full), dtype=complex)
    idx = np.searchsorted(f_full, freqs)
    valid = idx < len(f_full)
    hp_full[idx[valid]] = hp[valid]
    hc_full[idx[valid]] = hc[valid]

    # sky-average: combine +/x with factor sqrt(1/5) per polarization
    h_full = np.sqrt(1.0/5.0) * (hp_full + hc_full)
    signal = np.fft.irfft(h_full, n=N) / dt

    noise = lisa_noise_td(T, dt, channel=channel, seed=p.get("seed", 42))
    return t, signal, noise, signal + noise
