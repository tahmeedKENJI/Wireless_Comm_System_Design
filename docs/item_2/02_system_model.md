# 2. System model

Status: **complete** (Subitems 2.1 to 2.5 finalized; Subitem 2.6 numerical verification deferred to revisit later).

Primary anchor: F. Liu et al., *IEEE TSP*, 2022 (point-target model and CRB derivation).  
Companion anchor for dedicated sensing streams: X. Liu et al., *IEEE TSP*, 2020; H. Hua et al., *IEEE TVT*, 2023.

All physical parameters are defined in [docs/item_1/01_problem_setup.md](../item_1/01_problem_setup.md) and kept symbolic throughout the derivations.

## Subitems and full derivations

| Subitem / Subtask | Derivation file | Summary figure |
|---|---|---|
| **2.1** Transmit signal and covariance structure | [2_1_transmit_signal.md](2_1_transmit_signal.md) | [2_1_transmit_signal.png](../figures/item_2/2_1_transmit_signal.png) |
| **2.2** Communication channel model (Rician) | [2_2_channel_model.md](2_2_channel_model.md) | [2_2_channel_model.png](../figures/item_2/2_2_channel_model.png) |
| **2.3** Received communication signals and user SINR | [2_3_received_signals_sinr.md](2_3_received_signals_sinr.md) | [2_3_received_signals_sinr.png](../figures/item_2/2_3_received_signals_sinr.png) |
| **2.4** Radar echo model (monostatic point target) | [2_4_radar_echo_model.md](2_4_radar_echo_model.md) | [2_4_radar_echo_model.png](../figures/item_2/2_4_radar_echo_model.png) |
| **2.4.4** Echo SNR derivation (per snapshot and whole frame) | [2_4_4_echo_snr_derivation.md](2_4_4_echo_snr_derivation.md) | — |
| **2.5** Cramér-Rao bound (CRB) derivation for $`\theta_T`$ | [2_5_crb_derivation.md](2_5_crb_derivation.md) | [2_5_crb_derivation.png](../figures/item_2/2_5_crb_derivation.png) |

## Summary of key equations

### 2.1 Transmit signal and covariance structure

Full step-by-step derivation: [2_1_transmit_signal.md](2_1_transmit_signal.md)

The dual-functional baseband transmit vector over a frame of $`L`$ snapshots is

```math
\mathbf{x}[l] = \mathbf{W}\mathbf{s}_c[l] + \mathbf{s}_r[l], \qquad \mathbf{X} = \mathbf{W}\mathbf{S}_c + \mathbf{S}_r \in \mathbb{C}^{N_t \times L}.
```

With per-user rank-one matrices $`\mathbf{W}_k := \mathbf{w}_k \mathbf{w}_k^H \succeq \mathbf{0}`$ and sensing covariance $`\mathbf{R}_s \succeq \mathbf{0}`$, the large-$`L`$ sample covariance and total power constraint are

```math
\hat{\mathbf{R}}_X = \frac{1}{L}\mathbf{X}\mathbf{X}^H \approx \mathbf{R}_X = \sum_{k=1}^{K_u} \mathbf{W}_k + \mathbf{R}_s, \qquad \text{tr}(\mathbf{R}_X) \le P_T.
```

### 2.2 Communication channel model (Rician)

Full step-by-step derivation: [2_2_channel_model.md](2_2_channel_model.md)

With ULA steering vector $`[\mathbf{a}(\theta)]_n = e^{\,j 2\pi \frac{d}{\lambda} n \sin\theta}`$ and free-space amplitude gain $`\beta_k = \frac{\lambda}{4\pi r_k}`$, the Rician channel to user $`k \in \mathcal{K}`$ is

```math
\mathbf{h}_k = \beta_k \left(\sqrt{\frac{K}{K + 1}}\,\mathbf{a}(\theta_k) + \sqrt{\frac{1}{K + 1}}\,\mathbf{h}_{k,\text{NLoS}}\right), \qquad \mathbb{E}\left[\lVert \mathbf{h}_k\rVert_2^2\right] = N_t \beta_k^2.
```

### 2.3 Received communication signals and user SINR

Full step-by-step derivation: [2_3_received_signals_sinr.md](2_3_received_signals_sinr.md)

Under Type-I reception ($`\mathbf{H}_k := \mathbf{h}_k \mathbf{h}_k^H`$), user $`k`$'s SINR and linearized SINR threshold $`\gamma_k \ge \Gamma`$ are

```math
\gamma_k = \frac{\text{tr}(\mathbf{H}_k \mathbf{W}_k)}{\text{tr}(\mathbf{H}_k (\mathbf{R}_X - \mathbf{W}_k)) + \sigma_c^2}, \qquad \left(1 + \frac{1}{\Gamma}\right)\text{tr}(\mathbf{H}_k \mathbf{W}_k) - \text{tr}(\mathbf{H}_k \mathbf{R}_X) \ge \sigma_c^2.
```

### 2.4 Radar echo model and echo SNR

Full step-by-step derivations: [2_4_radar_echo_model.md](2_4_radar_echo_model.md) and [2_4_4_echo_snr_derivation.md](2_4_4_echo_snr_derivation.md)

With rank-one target response $`\mathbf{A}(\theta_T) := \mathbf{a}_r(\theta_T)\mathbf{a}_t(\theta_T)^H`$ and round-trip power gain $`\lvert \alpha\rvert^2 = \frac{\lambda^2 \sigma_{\text{rcs}}}{(4\pi)^3 r_T^4}`$, the frame-level radar echo and matched-filtered echo SNRs are

```math
\mathbf{Y}_r = \alpha\,\mathbf{A}(\theta_T)\mathbf{X} + \mathbf{Z}_r, \qquad \text{SNR}_{r,\text{snap}} = \frac{\lvert \alpha\rvert^2 N_r\,\mathbf{a}_t(\theta_T)^H \mathbf{R}_X \mathbf{a}_t(\theta_T)}{\sigma_r^2}, \qquad \text{SNR}_{r,\text{frame}} \approx L \cdot \text{SNR}_{r,\text{snap}}.
```

### 2.5 Cramér-Rao bound (CRB) for target angle $`\theta_T`$

Full step-by-step derivation: [2_5_crb_derivation.md](2_5_crb_derivation.md)

Treating $`\alpha = \alpha_R + j\alpha_I`$ as an unknown nuisance parameter, the Slepian-Bangs FIM and Schur complement yield

```math
\text{CRB}(\theta_T) = \frac{\sigma_r^2}{2 L \lvert \alpha\rvert^2}\left(\text{tr}(\dot{\mathbf{A}}\mathbf{R}_X\dot{\mathbf{A}}^H) - \frac{\left\lvert \text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)\right\rvert^2}{\text{tr}(\mathbf{A}\mathbf{R}_X\mathbf{A}^H)}\right)^{-1},
```

which is phase-center invariant and equals F. Liu et al. (2022, Eq. (19)) in centered ULA coordinates ($`\mathbf{a}_c^H \dot{\mathbf{a}}_c = 0`$):

```math
\text{CRB}(\theta_T) = \frac{\sigma_r^2}{2 L \lvert \alpha\rvert^2}\left(\lVert \dot{\mathbf{a}}_c\rVert_2^2\,(\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c) + N_r\,(\dot{\mathbf{a}}_c^H \mathbf{R}_X \dot{\mathbf{a}}_c) - \frac{N_r\left\lvert \mathbf{a}_c^H \mathbf{R}_X \dot{\mathbf{a}}_c\right\rvert^2}{\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c}\right)^{-1}.
```
