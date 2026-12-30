# 2.4 Radar echo model (monostatic point target)

Parent: [2. System model](02_system_model.md)  
Depends on: [2.1 Transmit signal](2_1_transmit_signal.md), [1. Problem setup](../item_1/01_problem_setup.md)  
Subtask derivation: [2.4.4 Echo SNR derivation](2_4_4_echo_snr_derivation.md)  
Summary figure: [2_4_radar_echo_model.png](../figures/item_2/2_4_radar_echo_model.png)

The BS operates as a monostatic colocated MIMO radar with $`N_t`$ transmit elements and $`N_r`$ receive elements ($`N_t = N_r = 10`$), sensing a single stationary far-field point target (the drone) at angle $`\theta_T`$ from array broadside and distance $`r_T`$.

## Target response matrix from round-trip propagation

Let $`\mathbf{a}_t(\theta_T) \in \mathbb{C}^{N_t}`$ and $`\mathbf{a}_r(\theta_T) \in \mathbb{C}^{N_r}`$ denote the transmit and receive steering vectors in direction $`\theta_T`$. Because the transmit and receive ULAs are colocated and identical, $`\mathbf{a}_t(\theta_T) = \mathbf{a}_r(\theta_T) = \mathbf{a}(\theta_T)`$ with entries

```math
[\mathbf{a}(\theta_T)]_n = e^{\,j 2\pi \frac{d}{\lambda} n \sin\theta_T}, \qquad n = 0, 1, \dots, N_t - 1.
```

Tracing the signal over the round trip (BS transmit array $`\to`$ drone $`\to`$ BS receive array) at snapshot $`l`$:

1. **Outbound leg (BS $`\to`$ drone):** The narrowband signal emitted by the $`N_t`$ transmit elements sums coherently at the drone's location to produce the scalar incident field $`s_{\text{inc}}[l] = \mathbf{a}_t(\theta_T)^H \mathbf{x}[l]`$.
2. **Point-target reflection:** The drone scatters the incident wave back toward the BS with complex reflection coefficient $`\alpha \in \mathbb{C}`$, giving the reflected scalar amplitude $`\alpha\,\mathbf{a}_t(\theta_T)^H \mathbf{x}[l]`$.
3. **Return leg (drone $`\to`$ BS):** The returning plane wave impinges on the $`N_r`$ receive elements with spatial signature $`\mathbf{a}_r(\theta_T)`$, producing the noise-free echo vector $`\alpha\,\mathbf{a}_r(\theta_T)\mathbf{a}_t(\theta_T)^H \mathbf{x}[l]`$.

Defining the rank-one target response matrix

```math
\mathbf{A}(\theta_T) := \mathbf{a}_r(\theta_T)\mathbf{a}_t(\theta_T)^H \in \mathbb{C}^{N_r \times N_t},
```

the received radar echo vector $`\mathbf{y}_r[l] \in \mathbb{C}^{N_r}`$ at snapshot $`l \in \lbrace 1, \dots, L\rbrace`$ is

```math
\mathbf{y}_r[l] = \alpha\,\mathbf{A}(\theta_T)\mathbf{x}[l] + \mathbf{z}_r[l],
```

where $`\mathbf{z}_r[l] \sim \mathcal{CN}(\mathbf{0}, \sigma_r^2 \mathbf{I}_{N_r})`$ is spatially and temporally white circularly symmetric complex Gaussian noise with per-antenna variance $`\sigma_r^2`$.

## Complex reflection coefficient $`\alpha`$ (radar range equation)

The magnitude squared $`\lvert \alpha\rvert^2`$ is the single-element round-trip power gain derived from the monostatic radar range equation for isotropic transmit and receive elements:

1. Power density incident on a target at distance $`r_T`$ from an isotropic radiator transmitting unit power: $`S_{\text{inc}} = \frac{1}{4\pi r_T^2}`$.
2. Power intercepted and reradiated isotropically by a target with radar cross section (RCS) $`\sigma_{\text{rcs}}`$: $`P_{\text{scat}} = \sigma_{\text{rcs}} S_{\text{inc}} = \frac{\sigma_{\text{rcs}}}{4\pi r_T^2}`$.
3. Power density returning to the BS at distance $`r_T`$: $`S_{\text{ret}} = \frac{P_{\text{scat}}}{4\pi r_T^2} = \frac{\sigma_{\text{rcs}}}{(4\pi)^2 r_T^4}`$.
4. Power captured by a single isotropic receive antenna of effective aperture $`A_e = \frac{\lambda^2}{4\pi}`$:

```math
\lvert \alpha\rvert^2 = S_{\text{ret}} A_e = \frac{\sigma_{\text{rcs}}}{(4\pi)^2 r_T^4} \cdot \frac{\lambda^2}{4\pi} = \frac{\lambda^2 \sigma_{\text{rcs}}}{(4\pi)^3 r_T^4}.
```

The complex coefficient $`\alpha = \lvert \alpha\rvert\,e^{j\phi_\alpha}`$ absorbs both this round-trip attenuation and the unknown reflection/propagation phase $`\phi_\alpha`$. Because neither the exact instantaneous RCS fluctuation nor the sub-wavelength phase is known to the BS, $`\alpha`$ is modeled as an unknown deterministic nuisance parameter when estimating $`\theta_T`$.

## Frame-level radar observation model

Stacking all $`L`$ received echo snapshots into $`\mathbf{Y}_r = [\mathbf{y}_r[1], \dots, \mathbf{y}_r[L]] \in \mathbb{C}^{N_r \times L}`$ and noise snapshots into $`\mathbf{Z}_r = [\mathbf{z}_r[1], \dots, \mathbf{z}_r[L]] \in \mathbb{C}^{N_r \times L}`$ gives the frame-level echo model (F. Liu et al., 2022):

```math
\mathbf{Y}_r = \alpha\,\mathbf{A}(\theta_T)\mathbf{X} + \mathbf{Z}_r,
```

under the standing assumptions from [docs/item_1/01_problem_setup.md](../item_1/01_problem_setup.md):

- The target is stationary over the $`L`$-snapshot coherent processing interval ($`\theta_T`$ and $`\alpha`$ stay constant across $`l = 1, \dots, L`$).
- Because the radar is monostatic, the transmitted frame $`\mathbf{X}`$ (both user streams and dedicated sensing streams) is completely known at the BS radar receiver.
- Clutter, ground-bounce multipath, echoes from ground users, and transmit-to-receive self-interference are neglected.

## Echo SNR (Subtask 2.4.4)

The full step-by-step derivation of the per-snapshot and whole-frame echo SNR via spatial and temporal matched filtering is in [2.4.4 Echo SNR derivation](2_4_4_echo_snr_derivation.md). The resulting expressions are:

```math
\text{SNR}_{r,\text{snap}} = \frac{\lvert \alpha\rvert^2 N_r\,\mathbf{a}_t(\theta_T)^H \mathbf{R}_X \mathbf{a}_t(\theta_T)}{\sigma_r^2}, \qquad \text{SNR}_{r,\text{frame}} \approx L \cdot \text{SNR}_{r,\text{snap}}.
```
