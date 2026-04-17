import numpy as np
from .noise import lisa_noise_td


def generate_dataset(params_list, T, dt, channel="A", snr_target=None, seed=0):
    results = []
    N = int(T / dt)
    for i, p in enumerate(params_list):
        t, noise = lisa_noise_td(T, dt, channel=channel, seed=seed + i)
        signal = p.get("signal", np.zeros(N))
        if len(signal) < N:
            signal = np.pad(signal, (0, N - len(signal)))
        elif len(signal) > N:
            signal = signal[:N]
        data = signal + noise
        results.append({"t": t, "signal": signal, "noise": noise, "data": data, "params": p})
    return results
