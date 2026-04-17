# LISA 波形模板工具链

## 工具链总览

| 工具 | 波源 | 类型 | GPU | TDI | 安装 |
|------|------|------|-----|-----|------|
| fastemriwaveforms (FEW) | EMRI | Inspiral | 是 | 需配合 fastlisaresponse | pip |
| BBHx | MBHB | 完整 IMR | 是 | 内置 | pip |
| fastlisaresponse | 通用 | TDI 响应 | 是 | A/E/T | pip |
| qnm | Kerr BH | QNM 频率 | 否 | 否 | pip |
| lisatools | 工具集 | PSD/SNR | 否 | PSD | pip |

## 1. EMRI 波形：FastEMRIWaveforms (FEW)

**包名**: `fastemriwaveforms`，导入为 `few`  
**GitHub**: https://github.com/BlackHolePerturbationToolkit/FastEMRIWaveforms  
**版本**: 2.0.0（2024）

### 可用模型
- `AAKWaveform`：Augmented Analytic Kludge，一般 Kerr 轨道（偏心+倾斜），最快
- `Pn5AAKWaveform`：5PN AAK，更高精度
- `FastSchwarzschildEccentricFlux`：精确 Teukolsky 振幅，Schwarzschild 偏心轨道

### 参数（AAKWaveform）
```python
from few.waveforms import GenerateEMRIWaveform
wave = GenerateEMRIWaveform("AAKWaveform", use_gpu=False)
h = wave(M, mu, a, p0, e0, x0, dist, qS, phiS, qK, phiK,
         Phi_phi0, Phi_theta0, Phi_r0, T=T, dt=dt)
```

### TDI 响应（fastlisaresponse）
```python
from fastlisaresponse import ResponseWrapper
resp = ResponseWrapper(wave_gen, T, dt, index_lambda=7, index_beta=8,
                       t0=10000.0, flip_hx=True, use_gpu=False,
                       remove_sky_coords=True, is_ecliptic_latitude=True,
                       remove_garbage=True)
A, E, T_ch = resp(params, T=T, dt=dt)
```

## 2. MBHB 波形：BBHx

**包名**: `bbhx`  
**GitHub**: https://github.com/mikekatz04/BBHx  
**版本**: 1.2.3（2023）

### 特点
- 基于 IMRPhenomHM，覆盖完整 Inspiral-Merger-Ringdown
- 内置 LISA TDI A/E/T 响应
- GPU 加速（需 CUDA）

### 参数
```python
from bbhx.waveformbuild import BBHWaveformFD
# m1, m2 [Msun], chi1, chi2, dist [Gpc], phi_ref, inc, lam, beta, psi, t_ref
```

## 3. QNM：qnm

**包名**: `qnm`  
**GitHub**: https://github.com/duetosymmetry/qnm  
**版本**: 0.4.4

### 用法
```python
import qnm
grav_220 = qnm.modes_cache(s=-2, l=2, m=2, n=0)
omega, cf, _ = grav_220(a=0.7)
# omega: complex QNM frequency (M*omega)
print(f"f = {omega.real/(2*np.pi):.4f}/M, tau = {-1/omega.imag:.4f}M")
```

## 4. LISA 噪声 PSD：lisatools

```python
from lisatools.sensitivity import get_sensitivity
psd_A = get_sensitivity(freqs, sens_fn="A1TDISens", return_type="PSD")
psd_E = get_sensitivity(freqs, sens_fn="E1TDISens", return_type="PSD")
psd_T = get_sensitivity(freqs, sens_fn="T1TDISens", return_type="PSD")
```

## 5. conda 环境配置

```bash
conda create -n lisa-gw python=3.11 -y
conda activate lisa-gw
pip install fastemriwaveforms bbhx fastlisaresponse lisatools qnm
```

## 验证结果（2026-04-17）

- EMRI AAK TDI-A：T=0.1yr, dt=10s → 313,581 样本，max|hA|=4.4e-24
- LISA 噪声 A 通道：T=3600s, dt=5s → 720 样本，RMS=1.3e-20
