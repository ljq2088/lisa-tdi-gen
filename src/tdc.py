"""TDC (Taiji Data Challenge) MBHB SNR using Taiji analytic PSD."""
import numpy as np
from .mbhb import mbhb_hphc_fd


def taiji_psd(freqs):
    """Taiji analytic PSD (strain^2/Hz), A/E channel sky-averaged.

    Based on Taiji design: L=3e9 m, arm length 3 Gm.
    Ref: Ruan et al. 2020, arXiv:2005.01677
    """
    L = 3e9  # 3 Gm arm length
    c = 3e8
    f0 = c / (2 * np.pi * L)  # ~15.9 mHz

    # Acceleration noise: Sa = 3e-30 (m/s^2)^2/Hz
    Sa = 3e-30 / (2 * np.pi * freqs)**4 / L**2
    # Optical path noise: Sop = 8e-24 m^2/Hz
    Sop = 8e-24 / L**2

    Sn = (20.0/3.0) * (Sa + Sop) * (1 + (freqs / (2*f0))**2)
    return Sn


def tdc_snr(params, channel="A"):
    """Matched-filter SNR using Taiji PSD."""
    p = params
    freqs, hp, hc = mbhb_hphc_fd(
        p["m1"], p["m2"], p.get("chi1z", 0.0), p.get("chi2z", 0.0),
        p["dist_gpc"], p.get("inc", 1.0), p.get("phi_ref", 0.0),
    )
    h2 = np.abs(hp)**2 + np.abs(hc)**2
    psd = taiji_psd(freqs)
    snr2 = 4.0 * (1.0/5.0) * np.trapz(h2 / psd, freqs)
    return float(np.sqrt(snr2))


def tdc_generate_mbhb(params, T, dt, channel="A"):
    """Generate MBHB signal + Taiji-colored noise in time domain."""
    from .ldc import ldc_generate_mbhb
    # Reuse LDC time-domain generation; noise uses LISA PSD (swap if Taiji noise needed)
    return ldc_generate_mbhb(params, T, dt, channel=channel)
