import numpy as np
import lal
import lalsimulation as lalsim
from lisatools.sensitivity import get_sensitivity


def mbhb_hphc_fd(m1_msun, m2_msun, chi1z, chi2z, dist_gpc,
                 inc, phi_ref, f_min=1e-4, f_max=0.5, df=1e-5,
                 approx="IMRPhenomXPHM"):
    m1 = m1_msun * lal.MSUN_SI
    m2 = m2_msun * lal.MSUN_SI
    dist = dist_gpc * 1e9 * lal.PC_SI
    hp_lal, hc_lal = lalsim.SimInspiralChooseFDWaveform(
        m1, m2,
        0.0, 0.0, chi1z,
        0.0, 0.0, chi2z,
        dist, inc, phi_ref,
        0.0, 0.0, 0.0,
        df, f_min, f_max, f_min,
        lal.CreateDict(),
        lalsim.GetApproximantFromString(approx),
    )
    N = len(hp_lal.data.data)
    freqs = np.arange(N) * df
    mask = (freqs >= f_min) & (freqs <= f_max)
    return freqs[mask], hp_lal.data.data[mask], hc_lal.data.data[mask]


def snr_lisa(m1_msun, m2_msun, chi1z, chi2z, dist_gpc,
             inc=1.0, phi_ref=0.0, f_min=1e-4, f_max=0.5, df=1e-5):
    freqs, hp, hc = mbhb_hphc_fd(m1_msun, m2_msun, chi1z, chi2z, dist_gpc,
                                   inc, phi_ref, f_min, f_max, df)
    h_eff = np.sqrt(0.2) * np.sqrt(np.abs(hp)**2 + np.abs(hc)**2)
    psd = get_sensitivity(freqs, sens_fn="A1TDISens", return_type="PSD")
    snr2 = 4.0 * np.trapz(h_eff**2 / psd, freqs)
    return float(np.sqrt(snr2))
