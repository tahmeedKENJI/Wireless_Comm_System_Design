# 2. System model

Status: **complete** (Subitems 2.1 to 2.5 finalized; Subitem 2.6 numerical verification deferred to revisit later).

Primary anchor: F. Liu et al., *IEEE TSP*, 2022 (point-target model and CRB derivation).  
Companion anchor for dedicated sensing streams: X. Liu et al., *IEEE TSP*, 2020; H. Hua et al., *IEEE TVT*, 2023.

All physical parameters are defined in [docs/01_problem_setup.md](01_problem_setup.md) and kept symbolic throughout the derivations.

## 2.1 Transmit signal and covariance structure

The BS is equipped with $`N_t`$ transmit antennas and serves $`K_u`$ single-antenna ground users indexed by $`k \in \mathcal{K} = \lbrace 1, \dots, K_u\rbrace`$ (in our setup, $`N_t = 10`$ and $`K_u = 4`$) while simultaneously probing a single far-field point target.

Transmission takes place over a coherent processing interval (CPI), or frame, of $`L`$ discrete-time snapshots indexed by $`l \in \lbrace 1, \dots, L\rbrace`$. Over one frame, the user channels and target geometry are assumed constant, so the precoder and sensing covariance remain fixed.

### Dual-functional transmit vector

Following X. Liu et al. (2020), the baseband transmit vector $`\mathbf{x}[l] \in \mathbb{C}^{N_t}`$ at snapshot $`l`$ superposes $`K_u`$ linearly precoded communication streams and an optional dedicated radar sensing signal:

```math
\mathbf{x}[l] = \mathbf{W}\mathbf{s}_c[l] + \mathbf{s}_r[l] = \sum_{k=1}^{K_u} \mathbf{w}_k s_k[l] + \mathbf{s}_r[l], \qquad l = 1, \dots, L,
```

where:

- $`\mathbf{W} = [\mathbf{w}_1, \dots, \mathbf{w}_{K_u}] \in \mathbb{C}^{N_t \times K_u}`$ is the communication precoding matrix, and $`\mathbf{w}_k \in \mathbb{C}^{N_t}`$ is the beamforming vector for user $`k`$.
- $`\mathbf{s}_c[l] = [s_1[l], \dots, s_{K_u}[l]]^T \in \mathbb{C}^{K_u}`$ collects the communication data symbols at snapshot $`l`$, where $`s_k[l] \in \mathbb{C}`$ is the symbol intended for user $`k`$ and $`(\cdot)^T`$ denotes transpose.
- $`\mathbf{s}_r[l] \in \mathbb{C}^{N_t}`$ is the dedicated sensing waveform vector at snapshot $`l`$, carrying no communication data and known to the BS radar receiver.

### Statistical assumptions

The communication symbols are modeled as zero-mean, unit-power, and mutually uncorrelated across users and snapshots:

```math
\mathbb{E}\left[\mathbf{s}_c[l]\right] = \mathbf{0}, \qquad \mathbb{E}\left[\mathbf{s}_c[l]\mathbf{s}_c[l]^H\right] = \mathbf{I}_{K_u},
```

where $`\mathbb{E}[\cdot]`$ denotes statistical expectation, $`(\cdot)^H`$ denotes conjugate transpose, and $`\mathbf{I}_{K_u}`$ is the $`K_u \times K_u`$ identity matrix.

The dedicated sensing signal is zero-mean, uncorrelated with the communication symbols, and characterized by a Hermitian positive semidefinite spatial covariance matrix $`\mathbf{R}_s \in \mathbb{C}^{N_t \times N_t}`$:

```math
\mathbb{E}\left[\mathbf{s}_r[l]\right] = \mathbf{0}, \qquad \mathbb{E}\left[\mathbf{s}_r[l]\mathbf{s}_r[l]^H\right] = \mathbf{R}_s \succeq \mathbf{0}, \qquad \mathbb{E}\left[\mathbf{s}_c[l]\mathbf{s}_r[l]^H\right] = \mathbf{0}.
```

Setting $`\mathbf{R}_s = \mathbf{0}`$ reduces the transmit model directly to the communication-only precoding structure used in the point-target section of F. Liu et al. (2022). Given an optimized $`\mathbf{R}_s`$ of rank $`r_s \le N_t`$, the sensing vector can be realized as $`\mathbf{s}_r[l] = \mathbf{W}_r \mathbf{u}[l]`$, where $`\mathbf{W}_r \in \mathbb{C}^{N_t \times r_s}`$ satisfies $`\mathbf{W}_r \mathbf{W}_r^H = \mathbf{R}_s`$ and $`\mathbf{u}[l] \in \mathbb{C}^{r_s}`$ is a unit-covariance pseudo-random sequence ($`\mathbb{E}[\mathbf{u}[l]\mathbf{u}[l]^H] = \mathbf{I}_{r_s}`$).

### Frame matrix and transmit covariance

Stacking all $`L`$ snapshots into a frame matrix $`\mathbf{X} = [\mathbf{x}[1], \dots, \mathbf{x}[L]] \in \mathbb{C}^{N_t \times L}`$ gives

```math
\mathbf{X} = \mathbf{W}\mathbf{S}_c + \mathbf{S}_r,
```

where $`\mathbf{S}_c = [\mathbf{s}_c[1], \dots, \mathbf{s}_c[L]] \in \mathbb{C}^{K_u \times L}`$ and $`\mathbf{S}_r = [\mathbf{s}_r[1], \dots, \mathbf{s}_r[L]] \in \mathbb{C}^{N_t \times L}`$.

Using the statistical assumptions above, the statistical transmit covariance matrix $`\mathbf{R}_X \in \mathbb{C}^{N_t \times N_t}`$ is

```math
\mathbf{R}_X = \mathbb{E}\left[\mathbf{x}[l]\mathbf{x}[l]^H\right] = \mathbf{W}\mathbb{E}\left[\mathbf{s}_c[l]\mathbf{s}_c[l]^H\right]\mathbf{W}^H + \mathbb{E}\left[\mathbf{s}_r[l]\mathbf{s}_r[l]^H\right] = \mathbf{W}\mathbf{W}^H + \mathbf{R}_s.
```

Introducing the per-user rank-one covariance matrices $`\mathbf{W}_k := \mathbf{w}_k \mathbf{w}_k^H \succeq \mathbf{0}`$ ($`\text{rank}(\mathbf{W}_k) \le 1`$), this can be written linearly in $`\lbrace \mathbf{W}_k\rbrace_{k=1}^{K_u}`$ and $`\mathbf{R}_s`$:

```math
\mathbf{R}_X = \sum_{k=1}^{K_u} \mathbf{W}_k + \mathbf{R}_s.
```

### Large-$`L`$ sample covariance approximation

The radar echo over one frame depends on the finite-sample transmit covariance $`\hat{\mathbf{R}}_X := \frac{1}{L}\mathbf{X}\mathbf{X}^H`$. Following F. Liu et al. (2022), when $`L`$ is sufficiently large (and the streams are independent across snapshots or designed to be asymptotically orthogonal over the frame),

```math
\frac{1}{L}\mathbf{S}_c\mathbf{S}_c^H \approx \mathbf{I}_{K_u}, \qquad \frac{1}{L}\mathbf{S}_r\mathbf{S}_r^H \approx \mathbf{R}_s, \qquad \frac{1}{L}\mathbf{S}_c\mathbf{S}_r^H \approx \mathbf{0},
```

which yields

```math
\hat{\mathbf{R}}_X = \frac{1}{L}\mathbf{X}\mathbf{X}^H \approx \mathbf{R}_X = \sum_{k=1}^{K_u} \mathbf{W}_k + \mathbf{R}_s.
```

In our setup $`L = 4096 \gg N_t = 10`$, so this approximation is tight. It couples both communication SINR and radar CRB to the same optimization variables $`(\lbrace \mathbf{W}_k\rbrace_{k=1}^{K_u}, \mathbf{R}_s)`$.

### Total transmit power constraint

The average total power radiated across all $`N_t`$ transmit antennas per snapshot is bounded by the transmit power budget $`P_T`$:

```math
\mathbb{E}\left[\lVert \mathbf{x}[l]\rVert_2^2\right] = \text{tr}(\mathbf{R}_X) = \sum_{k=1}^{K_u} \lVert \mathbf{w}_k\rVert_2^2 + \text{tr}(\mathbf{R}_s) \le P_T,
```

where $`\lVert \cdot\rVert_2`$ is the Euclidean norm and $`\text{tr}(\cdot)`$ is the matrix trace.

### Role of $`\mathbf{R}_s`$ (spatial degrees of freedom)

Because $`\text{rank}(\mathbf{W}\mathbf{W}^H) \le K_u = 4 < N_t = 10`$, communication beams alone span at most a 4-dimensional subspace of $`\mathbb{C}^{N_t}`$. Including $`\mathbf{R}_s \succeq \mathbf{0}`$ restores full transmit-covariance flexibility (up to rank $`N_t`$) when extra probing power or directional diversity is needed for the sensing constraint. *(Note: revisit and unpack the subspace/degrees-of-freedom intuition in detail later.)*

## 2.2 Communication channel model (Rician)

Each ground user $`k \in \mathcal{K}`$ has a single isotropic antenna and lies in the far field of the BS transmit ULA. The narrowband downlink channel vector from the BS to user $`k`$ is denoted by $`\mathbf{h}_k \in \mathbb{C}^{N_t}`$.

### Steering vector and free-space path loss

From [docs/01_problem_setup.md](01_problem_setup.md), the transmit ULA steering vector at angle $`\theta`$ measured from array broadside (positive toward the horizon) is $`\mathbf{a}(\theta) \in \mathbb{C}^{N_t}`$ with entries

```math
[\mathbf{a}(\theta)]_n = e^{\,j 2\pi \frac{d}{\lambda} n \sin\theta}, \qquad n = 0, 1, \dots, N_t - 1,
```

where $`d`$ is the element spacing ($`d = \lambda/2`$), $`\lambda = c/f_c`$ is the carrier wavelength, and $`j = \sqrt{-1}`$. Each entry has unit magnitude, so $`\lVert \mathbf{a}(\theta)\rVert_2^2 = N_t`$.

At distance $`r_k`$ between the BS and user $`k`$, the free-space path-loss amplitude gain is

```math
\beta_k = \frac{\lambda}{4\pi r_k},
```

corresponding to a path-loss power gain of $`\beta_k^2 = \left(\frac{\lambda}{4\pi r_k}\right)^2`$.

### Rician fading model

To capture the strong geometric LoS link at mmWave ($`f_c = 30\text{ GHz}`$) alongside local scattering, $`\mathbf{h}_k`$ is modeled as a Rician channel:

```math
\mathbf{h}_k = \beta_k \left(\sqrt{\frac{K}{K + 1}}\,\mathbf{h}_{k,\text{LoS}} + \sqrt{\frac{1}{K + 1}}\,\mathbf{h}_{k,\text{NLoS}}\right), \qquad k \in \mathcal{K},
```

where:

- $`K \ge 0`$ is the linear Rician $`K`$-factor, defined as the power ratio between the LoS and NLoS components ($`K = 10`$, i.e., $`10\text{ dB}`$, in our setup).
- $`\mathbf{h}_{k,\text{LoS}} = \mathbf{a}(\theta_k) \in \mathbb{C}^{N_t}`$ is the deterministic LoS steering vector at user $`k`$'s angle $`\theta_k`$ from broadside. Any common propagation phase factor $`e^{-j 2\pi r_k / \lambda}`$ is omitted without loss of generality because it cancels in $`|\mathbf{h}_k^H \mathbf{w}_j|^2`$ and in the outer product $`\mathbf{h}_k \mathbf{h}_k^H`$.
- $`\mathbf{h}_{k,\text{NLoS}} \sim \mathcal{CN}(\mathbf{0}, \mathbf{I}_{N_t})`$ is the scattered NLoS component, modeled as i.i.d. zero-mean circularly symmetric complex Gaussian with unit variance per antenna element and independent across users.

### Power normalization check

Because $`\lVert \mathbf{h}_{k,\text{LoS}}\rVert_2^2 = N_t`$ and $`\mathbb{E}\left[\lVert \mathbf{h}_{k,\text{NLoS}}\rVert_2^2\right] = \text{tr}(\mathbf{I}_{N_t}) = N_t`$, the average channel power gain is

```math
\mathbb{E}\left[\lVert \mathbf{h}_k\rVert_2^2\right] = \beta_k^2 \left(\frac{K}{K + 1} N_t + \frac{1}{K + 1} N_t\right) = N_t \beta_k^2 = N_t \left(\frac{\lambda}{4\pi r_k}\right)^2,
```

independent of $`K`$. As $`K \to \infty`$, the model reduces to pure LoS ($`\mathbf{h}_k = \beta_k \mathbf{a}(\theta_k)`$), matching the link-budget numbers in [docs/01_problem_setup.md](01_problem_setup.md); at $`K = 0`$, it reduces to i.i.d. Rayleigh fading $`\mathbf{h}_k \sim \mathcal{CN}(\mathbf{0}, \beta_k^2 \mathbf{I}_{N_t})`$ with the same average path power.

### Block-fading and CSI assumption

Stacking all user channels into $`\mathbf{H} = [\mathbf{h}_1, \dots, \mathbf{h}_{K_u}] \in \mathbb{C}^{N_t \times K_u}`$, we adopt a block-fading model: $`\mathbf{H}`$ stays constant over all $`L`$ snapshots of a frame and is drawn independently across Monte Carlo realizations. The BS is assumed to have perfect channel state information (CSI) of $`\mathbf{H}`$ at the start of each frame; imperfect CSI ($`\mathbf{h}_k = \hat{\mathbf{h}}_k + \mathbf{e}_k`$) is deferred to a later extension.

## 2.3 Received communication signals and user SINR

At snapshot $`l \in \lbrace 1, \dots, L\rbrace`$, the baseband scalar signal received by single-antenna user $`k \in \mathcal{K}`$ is

```math
y_k[l] = \mathbf{h}_k^H \mathbf{x}[l] + n_k[l] = \underbrace{\mathbf{h}_k^H \mathbf{w}_k s_k[l]}_{\text{desired signal}} + \underbrace{\sum_{j \in \mathcal{K} \setminus \lbrace k\rbrace} \mathbf{h}_k^H \mathbf{w}_j s_j[l]}_{\text{multi-user interference}} + \underbrace{\mathbf{h}_k^H \mathbf{s}_r[l]}_{\text{sensing interference}} + \underbrace{n_k[l]}_{\text{AWGN}},
```

where $`n_k[l] \sim \mathcal{CN}(0, \sigma_c^2)`$ is the additive white Gaussian noise (AWGN) at user $`k`$ with variance $`\sigma_c^2`$, independent of $`\mathbf{s}_c[l]`$ and $`\mathbf{s}_r[l]`$ and independent across users and snapshots.

Stacking all $`K_u`$ users over the $`L`$-snapshot frame yields the compact communication reception model

```math
\mathbf{Y}_c = \mathbf{H}^H \mathbf{X} + \mathbf{N}_c \in \mathbb{C}^{K_u \times L},
```

where $`[\mathbf{Y}_c]_{k,l} = y_k[l]`$ and $`[\mathbf{N}_c]_{k,l} = n_k[l]`$.

### User SINR

Following the Type-I receiver model (H. Hua et al., 2023; X. Liu et al., 2020), user $`k`$ does not cancel the dedicated sensing signal $`\mathbf{s}_r[l]`$ and treats both multi-user interference and sensing interference as noise. Using the statistical assumptions from Section 2.1:

- Desired signal power: $`\mathbb{E}\left[|\mathbf{h}_k^H \mathbf{w}_k s_k[l]|^2\right] = |\mathbf{h}_k^H \mathbf{w}_k|^2`$.
- Multi-user interference power: $`\sum_{j \neq k} |\mathbf{h}_k^H \mathbf{w}_j|^2`$.
- Dedicated sensing interference power: $`\mathbb{E}\left[|\mathbf{h}_k^H \mathbf{s}_r[l]|^2\right] = \mathbf{h}_k^H \mathbf{R}_s \mathbf{h}_k`$.
- Receiver noise power: $`\sigma_c^2`$.

The SINR $`\gamma_k`$ of user $`k`$ at every snapshot is therefore

```math
\gamma_k(\mathbf{W}, \mathbf{R}_s) = \frac{|\mathbf{h}_k^H \mathbf{w}_k|^2}{\sum_{j \neq k} |\mathbf{h}_k^H \mathbf{w}_j|^2 + \mathbf{h}_k^H \mathbf{R}_s \mathbf{h}_k + \sigma_c^2}, \qquad k \in \mathcal{K}.
```

Notice that $`\gamma_k`$ is independent of both the snapshot index $`l`$ and the frame length $`L`$.

### Covariance (trace) form for optimization

Define the rank-one channel matrix $`\mathbf{H}_k := \mathbf{h}_k \mathbf{h}_k^H \succeq \mathbf{0}`$. Recalling $`\mathbf{W}_k = \mathbf{w}_k \mathbf{w}_k^H`$ and $`\mathbf{R}_X = \sum_{j=1}^{K_u} \mathbf{W}_j + \mathbf{R}_s`$, we have $`|\mathbf{h}_k^H \mathbf{w}_k|^2 = \text{tr}(\mathbf{H}_k \mathbf{W}_k)`$ and $`\sum_{j \neq k} |\mathbf{h}_k^H \mathbf{w}_j|^2 + \mathbf{h}_k^H \mathbf{R}_s \mathbf{h}_k = \text{tr}(\mathbf{H}_k (\mathbf{R}_X - \mathbf{W}_k))`$, which gives

```math
\gamma_k(\lbrace \mathbf{W}_j\rbrace, \mathbf{R}_X) = \frac{\text{tr}(\mathbf{H}_k \mathbf{W}_k)}{\text{tr}(\mathbf{H}_k (\mathbf{R}_X - \mathbf{W}_k)) + \sigma_c^2}.
```

Consequently, for any positive SINR threshold $`\Gamma > 0`$, the requirement $`\gamma_k \ge \Gamma`$ rearranges into a linear (affine) inequality in $`(\mathbf{W}_k, \mathbf{R}_X)`$:

```math
\left(1 + \frac{1}{\Gamma}\right)\text{tr}(\mathbf{H}_k \mathbf{W}_k) - \text{tr}(\mathbf{H}_k \mathbf{R}_X) \ge \sigma_c^2, \qquad k \in \mathcal{K}.
```

This form feeds directly into the semidefinite relaxation (SDR) formulation in item 3.

## 2.4 Radar echo model (monostatic point target)

The BS operates as a monostatic colocated MIMO radar with $`N_t`$ transmit elements and $`N_r`$ receive elements ($`N_t = N_r = 10`$), sensing a single stationary far-field point target (the drone) at angle $`\theta_T`$ from array broadside and distance $`r_T`$.

### Target response matrix

Let $`\mathbf{a}_t(\theta_T) \in \mathbb{C}^{N_t}`$ and $`\mathbf{a}_r(\theta_T) \in \mathbb{C}^{N_r}`$ denote the transmit and receive steering vectors in direction $`\theta_T`$. Because the transmit and receive ULAs are colocated and identical, $`\mathbf{a}_t(\theta_T) = \mathbf{a}_r(\theta_T) = \mathbf{a}(\theta_T)`$ with entries $`[\mathbf{a}(\theta_T)]_n = e^{\,j 2\pi \frac{d}{\lambda} n \sin\theta_T}`$ ($`n = 0, \dots, N_t - 1`$).

Over the round trip (BS transmit array $`\to`$ drone $`\to`$ BS receive array), the outgoing wave arriving at the drone at snapshot $`l`$ is the scalar $`\mathbf{a}_t(\theta_T)^H \mathbf{x}[l]`$, which is reflected by the point target with complex reflection coefficient $`\alpha \in \mathbb{C}`$ and received across the $`N_r`$ antennas along $`\mathbf{a}_r(\theta_T)`$. Defining the rank-one target response matrix

```math
\mathbf{A}(\theta_T) := \mathbf{a}_r(\theta_T)\mathbf{a}_t(\theta_T)^H \in \mathbb{C}^{N_r \times N_t},
```

the received radar echo vector $`\mathbf{y}_r[l] \in \mathbb{C}^{N_r}`$ at snapshot $`l \in \lbrace 1, \dots, L\rbrace`$ is

```math
\mathbf{y}_r[l] = \alpha\,\mathbf{A}(\theta_T)\mathbf{x}[l] + \mathbf{z}_r[l],
```

where $`\mathbf{z}_r[l] \sim \mathcal{CN}(\mathbf{0}, \sigma_r^2 \mathbf{I}_{N_r})`$ is spatially and temporally white circularly symmetric complex Gaussian noise with per-antenna variance $`\sigma_r^2`$.

### Complex reflection coefficient $`\alpha`$

Following the monostatic radar range equation, the single-element round-trip power gain is

```math
|\alpha|^2 = \frac{\lambda^2 \sigma_{\text{rcs}}}{(4\pi)^3 r_T^4},
```

where $`\sigma_{\text{rcs}}`$ is the drone's radar cross section (RCS). The complex coefficient $`\alpha = |\alpha|\,e^{j\phi_\alpha}`$ absorbs both this round-trip attenuation and the unknown reflection/propagation phase $`\phi_\alpha`$. Because neither the exact instantaneous RCS fluctuation nor the sub-wavelength phase is known to the BS, $`\alpha`$ is modeled as an unknown deterministic nuisance parameter when estimating $`\theta_T`$.

### Frame-level radar observation model

Stacking all $`L`$ received echo snapshots into $`\mathbf{Y}_r = [\mathbf{y}_r[1], \dots, \mathbf{y}_r[L]] \in \mathbb{C}^{N_r \times L}`$ and noise snapshots into $`\mathbf{Z}_r = [\mathbf{z}_r[1], \dots, \mathbf{z}_r[L]] \in \mathbb{C}^{N_r \times L}`$ gives the frame-level echo model (F. Liu et al., 2022):

```math
\mathbf{Y}_r = \alpha\,\mathbf{A}(\theta_T)\mathbf{X} + \mathbf{Z}_r,
```

under the following standing assumptions from [docs/01_problem_setup.md](01_problem_setup.md):

- The target is stationary over the $`L`$-snapshot coherent processing interval ($`\theta_T`$ and $`\alpha`$ stay constant across $`l = 1, \dots, L`$).
- Because the radar is monostatic, the transmitted frame $`\mathbf{X}`$ (both user streams and dedicated sensing streams) is completely known at the BS radar receiver.
- Clutter, ground-bounce multipath, echoes from ground users, and transmit-to-receive self-interference are neglected.

### Echo SNR derivation (per snapshot and whole frame)

Because all $`N_r`$ receive antennas observe the echo along $`\mathbf{a}_r(\theta_T)`$, applying the unit-norm spatial matched filter $`\mathbf{u}_r = \mathbf{a}_r(\theta_T) / \sqrt{N_r}`$ ($`\lVert \mathbf{u}_r\rVert_2 = 1`$) to snapshot $`l`$ yields

```math
y_{\text{comb}}[l] = \mathbf{u}_r^H \mathbf{y}_r[l] = \alpha\sqrt{N_r}\,\mathbf{a}_t(\theta_T)^H \mathbf{x}[l] + \mathbf{u}_r^H \mathbf{z}_r[l].
```

The combined echo power is $`\mathbb{E}\left[|\alpha\sqrt{N_r}\,\mathbf{a}_t(\theta_T)^H \mathbf{x}[l]|^2\right] = |\alpha|^2 N_r\,\mathbf{a}_t(\theta_T)^H \mathbf{R}_X \mathbf{a}_t(\theta_T)`$, while the combined noise power remains $`\mathbb{E}\left[|\mathbf{u}_r^H \mathbf{z}_r[l]|^2\right] = \sigma_r^2 \lVert \mathbf{u}_r\rVert_2^2 = \sigma_r^2`$. The **per-snapshot echo SNR** is therefore

```math
\text{SNR}_{r,\text{snap}} = \frac{|\alpha|^2 N_r\,\mathbf{a}_t(\theta_T)^H \mathbf{R}_X \mathbf{a}_t(\theta_T)}{\sigma_r^2}.
```

Across the full $`L`$-snapshot frame, stacking $`\mathbf{y}_{\text{comb}}^T = \alpha\sqrt{N_r}\,\mathbf{a}_t(\theta_T)^H \mathbf{X} + \tilde{\mathbf{z}}^T`$ (with $`\tilde{\mathbf{z}} \sim \mathcal{CN}(\mathbf{0}, \sigma_r^2 \mathbf{I}_L)`$) and applying the unit-norm temporal matched filter $`\mathbf{q} = \mathbf{v} / \lVert \mathbf{v}\rVert_2`$, where $`\mathbf{v}^H = \mathbf{a}_t(\theta_T)^H \mathbf{X}`$ is known at the monostatic BS, coherently sums all $`L`$ echoes while keeping noise power at $`\sigma_r^2 \lVert \mathbf{q}\rVert_2^2 = \sigma_r^2`$. Using $`\mathbf{X}\mathbf{X}^H \approx L\mathbf{R}_X`$, the **whole-frame echo SNR** is

```math
\text{SNR}_{r,\text{frame}} = \frac{|\alpha|^2 N_r\,\mathbf{a}_t(\theta_T)^H (\mathbf{X}\mathbf{X}^H) \mathbf{a}_t(\theta_T)}{\sigma_r^2} \approx \frac{L\,|\alpha|^2 N_r\,\mathbf{a}_t(\theta_T)^H \mathbf{R}_X \mathbf{a}_t(\theta_T)}{\sigma_r^2} = L \cdot \text{SNR}_{r,\text{snap}}.
```

For a dedicated beam aimed directly at the drone ($`\mathbf{R}_X = \frac{P_T}{N_t}\mathbf{a}_t(\theta_T)\mathbf{a}_t(\theta_T)^H`$), $`\mathbf{a}_t(\theta_T)^H \mathbf{R}_X \mathbf{a}_t(\theta_T) = N_t P_T`$, giving $`\text{SNR}_{r,\text{snap}} = P_T |\alpha|^2 N_t N_r / \sigma_r^2`$ ($`-26.5\text{ dB}`$ for $`\sigma_{\text{rcs}} = 0.1\text{ m}^2`$) and $`\text{SNR}_{r,\text{frame}} = L P_T |\alpha|^2 N_t N_r / \sigma_r^2`$ ($`+9.6\text{ dB}`$ for $`L = 4096`$), matching `scripts/geometry_check.py`.

## 2.5 Cramér-Rao bound (CRB) derivation for target angle $`\theta_T`$

We derive the Cramér-Rao bound on unbiased estimation of the target angle $`\theta_T`$ from the frame-level radar echo $`\mathbf{Y}_r = \alpha\,\mathbf{A}(\theta_T)\mathbf{X} + \mathbf{Z}_r`$, following F. Liu et al. (2022).

### Unknown parameter vector and vectorized observation

Because the complex reflection coefficient $`\alpha = \alpha_R + j\alpha_I`$ (with $`\alpha_R = \text{Re}(\alpha)`$ and $`\alpha_I = \text{Im}(\alpha)`$) is an unknown deterministic nuisance parameter, the real unknown parameter vector is

```math
\boldsymbol{\xi} = \begin{bmatrix} \theta_T \\ \alpha_R \\ \alpha_I \end{bmatrix} \in \mathbb{R}^3.
```

Vectorizing $`\mathbf{Y}_r`$ by stacking its $`L`$ columns yields

```math
\tilde{\mathbf{y}}_r := \text{vec}(\mathbf{Y}_r) = \underbrace{\alpha\,\text{vec}(\mathbf{A}(\theta_T)\mathbf{X})}_{\boldsymbol{\mu}(\boldsymbol{\xi})} + \underbrace{\text{vec}(\mathbf{Z}_r)}_{\tilde{\mathbf{z}}_r} \in \mathbb{C}^{N_r L},
```

where $`\tilde{\mathbf{z}}_r \sim \mathcal{CN}(\mathbf{0}, \sigma_r^2 \mathbf{I}_{N_r L})`$.

### Steering-vector and response-matrix derivatives

Differentiating $`[\mathbf{a}(\theta)]_n = e^{\,j 2\pi \frac{d}{\lambda} n \sin\theta}`$ ($`n = 0, \dots, N - 1`$) with respect to $`\theta`$ (in radians) gives

```math
\dot{\mathbf{a}}(\theta) := \frac{\partial \mathbf{a}(\theta)}{\partial \theta} = j 2\pi \frac{d}{\lambda} \cos\theta\,\mathbf{D}_N\,\mathbf{a}(\theta),
```

where $`\mathbf{D}_N := \text{diag}(0, 1, \dots, N - 1)`$. Applying the product rule to $`\mathbf{A}(\theta_T) = \mathbf{a}_r(\theta_T)\mathbf{a}_t(\theta_T)^H`$ yields

```math
\dot{\mathbf{A}}(\theta_T) := \frac{\partial \mathbf{A}(\theta_T)}{\partial \theta_T} = \dot{\mathbf{a}}_r(\theta_T)\mathbf{a}_t(\theta_T)^H + \mathbf{a}_r(\theta_T)\dot{\mathbf{a}}_t(\theta_T)^H.
```

The partial derivatives of the noise-free echo $`\boldsymbol{\mu}(\boldsymbol{\xi})`$ with respect to the three entries of $`\boldsymbol{\xi}`$ are

```math
\frac{\partial \boldsymbol{\mu}}{\partial \theta_T} = \alpha\,\text{vec}(\dot{\mathbf{A}}\mathbf{X}), \qquad \frac{\partial \boldsymbol{\mu}}{\partial \alpha_R} = \text{vec}(\mathbf{A}\mathbf{X}), \qquad \frac{\partial \boldsymbol{\mu}}{\partial \alpha_I} = j\,\text{vec}(\mathbf{A}\mathbf{X}),
```

writing $`\mathbf{A} = \mathbf{A}(\theta_T)`$ and $`\dot{\mathbf{A}} = \dot{\mathbf{A}}(\theta_T)`$ for brevity.

### Fisher Information Matrix (Slepian-Bangs formula)

For $`\tilde{\mathbf{y}}_r \sim \mathcal{CN}(\boldsymbol{\mu}(\boldsymbol{\xi}), \sigma_r^2 \mathbf{I}_{N_r L})`$ with constant noise variance $`\sigma_r^2`$, the $`(p, q)`$ entry of the $`3 \times 3`$ Fisher Information Matrix (FIM) $`\mathbf{J}(\boldsymbol{\xi})`$ is given by the Slepian-Bangs formula:

```math
[\mathbf{J}(\boldsymbol{\xi})]_{p,q} = \frac{2}{\sigma_r^2}\,\text{Re}\left\lbrace \left(\frac{\partial \boldsymbol{\mu}}{\partial \xi_p}\right)^H \left(\frac{\partial \boldsymbol{\mu}}{\partial \xi_q}\right)\right\rbrace, \qquad p, q \in \lbrace 1, 2, 3\rbrace.
```

Partitioning $`\mathbf{J}(\boldsymbol{\xi})`$ into $`\theta_T`$ and $`\boldsymbol{\alpha} = [\alpha_R, \alpha_I]^T`$ as

```math
\mathbf{J}(\boldsymbol{\xi}) = \begin{bmatrix} J_{\theta\theta} & \mathbf{J}_{\theta\alpha} \\ \mathbf{J}_{\theta\alpha}^T & \mathbf{J}_{\alpha\alpha} \end{bmatrix},
```

and applying $`\text{vec}(\mathbf{M}_1)^H \text{vec}(\mathbf{M}_2) = \text{tr}(\mathbf{M}_2 \mathbf{M}_1^H)`$ together with $`\mathbf{X}\mathbf{X}^H \approx L\mathbf{R}_X`$, the three blocks evaluate to:

```math
J_{\theta\theta} = \frac{2 L |\alpha|^2}{\sigma_r^2}\,\text{tr}(\dot{\mathbf{A}}\mathbf{R}_X\dot{\mathbf{A}}^H),
```

```math
\mathbf{J}_{\alpha\alpha} = \frac{2 L}{\sigma_r^2}\,\text{tr}(\mathbf{A}\mathbf{R}_X\mathbf{A}^H)\,\mathbf{I}_2,
```

```math
\mathbf{J}_{\theta\alpha} = \frac{2 L}{\sigma_r^2}\begin{bmatrix} \text{Re}\left\lbrace \alpha^*\,\text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)\right\rbrace & -\text{Im}\left\lbrace \alpha^*\,\text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)\right\rbrace \end{bmatrix}.
```

### Closed-form $`\text{CRB}(\theta_T)`$ via Schur complement

Eliminating the nuisance parameter $`\boldsymbol{\alpha}`$ via the Schur complement gives the Equivalent Fisher Information $`J_{\text{eff}}(\theta_T) = J_{\theta\theta} - \mathbf{J}_{\theta\alpha}\mathbf{J}_{\alpha\alpha}^{-1}\mathbf{J}_{\theta\alpha}^T`$. Since $`\mathbf{J}_{\theta\alpha}\mathbf{J}_{\theta\alpha}^T = \left(\frac{2L}{\sigma_r^2}\right)^2 |\alpha|^2 \left\lvert \text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)\right\rvert^2`$, the unknown phase $`\angle\alpha`$ cancels identically, yielding

```math
\text{CRB}(\theta_T) = \left[\mathbf{J}(\boldsymbol{\xi})^{-1}\right]_{1,1} = \frac{\sigma_r^2}{2 L |\alpha|^2}\left(\text{tr}(\dot{\mathbf{A}}\mathbf{R}_X\dot{\mathbf{A}}^H) - \frac{\left\lvert \text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)\right\rvert^2}{\text{tr}(\mathbf{A}\mathbf{R}_X\mathbf{A}^H)}\right)^{-1}.
```

### Sanity checks and physical properties

- **Scaling:** $`\text{CRB}(\theta_T) \propto \frac{\sigma_r^2}{L |\alpha|^2 P_T}`$ and is completely independent of $`\angle\alpha`$.
- **Angular dependence:** Because $`\dot{\mathbf{a}}(\theta_T) \propto \cos\theta_T`$, $`\text{CRB}(\theta_T) \propto 1 / \cos^2\theta_T`$. For our drone at $`\theta_T = +21.0^\circ`$, $`\cos^2(21.0^\circ) \approx 0.872`$, close to broadside peak sensitivity.
- **Reference-point invariance:** Shifting the array phase center from $`n = 0, \dots, N - 1`$ to symmetric indices $`n_c = n - \frac{N - 1}{2}`$ multiplies $`\mathbf{A}(\theta_T)`$ by a scalar phase $`e^{j\psi(\theta_T)}`$, which is absorbed into $`\angle\alpha`$. Because the Schur complement retains the cross-term $`\mathbf{J}_{\theta\alpha}`$, both indexings yield the exact same $`\text{CRB}(\theta_T)`$. In centered coordinates ($`\mathbf{a}_c^H \dot{\mathbf{a}}_c = 0`$), the formula simplifies to (F. Liu et al., 2022, Eq. (19)):

  ```math
  \text{CRB}(\theta_T) = \frac{\sigma_r^2}{2 L |\alpha|^2}\left(\lVert \dot{\mathbf{a}}_c\rVert_2^2\,(\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c) + N_r\,(\dot{\mathbf{a}}_c^H \mathbf{R}_X \dot{\mathbf{a}}_c) - \frac{N_r\left\lvert \mathbf{a}_c^H \mathbf{R}_X \dot{\mathbf{a}}_c\right\rvert^2}{\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c}\right)^{-1}.
  ```

- **Beamforming and rank intuition:** Non-zero target illumination ($`\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c > 0`$) is required for a finite CRB. The first term ($`\lVert \dot{\mathbf{a}}_c\rVert_2^2\,\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c`$) captures receive-array angular resolution, while the remaining two terms are non-negative by Cauchy-Schwarz (zero for any rank-1 $`\mathbf{R}_X`$, strictly positive when $`\mathbf{R}_X`$ has rank $`\ge 2`$ spanning both $`\mathbf{a}_c`$ and $`\dot{\mathbf{a}}_c`$). Because $`\text{CRB}(\theta_T)`$ depends on $`\mathbf{R}_X`$ only through three linear trace terms, the constraint $`\text{CRB}(\theta_T) \le \Gamma_s`$ converts directly into a convex linear matrix inequality (LMI) in item 3.
