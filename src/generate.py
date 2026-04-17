import numpy as np
from .noise import lisa_noise_td


def generate_dataset(signals, T, dt, channel="A", seed=0):
    """Generate aligned TDI signal+noise dataset.

    Args:
        signals: list of 1-D arrays (or None for noise-only). Each is a pre-computed
                 TDI channel strain of arbitrary length; will be zero-padded or truncated to N.
        T: duration in seconds
        dt: sampling interval in seconds
        channel: "A", "E", or "T"
        seed: base random seed (incremented per sample)

    Returns:
        dict with keys:
            t      : (N,) time array
            signal : (n_samples, N) signal array
            noise  : (n_samples, N) noise array
            data   : (n_samples, N) signal + noise
    """
    N = int(T / dt)
    t = np.arange(N) * dt
    n_samples = len(signals)

    sig_arr = np.zeros((n_samples, N))
    noise_arr = np.zeros((n_samples, N))

    for i, s in enumerate(signals):
        _, noise = lisa_noise_td(T, dt, channel=channel, seed=seed + i)
        noise_arr[i] = noise
        if s is not None:
            s = np.asarray(s, dtype=float)
            L = min(len(s), N)
            sig_arr[i, :L] = s[:L]

    return {"t": t, "signal": sig_arr, "noise": noise_arr, "data": sig_arr + noise_arr}