# 2.2 Communication channel model (Rician)

Parent: [2. System model](02_system_model.md)  
Parameters: [1. Problem setup](../item_1/01_problem_setup.md)  
Summary figure: [2_2_channel_model.png](../figures/item_2/2_2_channel_model.png)

Each ground user $`k \in \mathcal{K}`$ has a single isotropic antenna and lies in the far field of the BS transmit ULA. The narrowband downlink channel vector from the BS to user $`k`$ is denoted by $`\mathbf{h}_k \in \mathbb{C}^{N_t}`$.

## Steering vector from array geometry

From [docs/item_1/01_problem_setup.md](../item_1/01_problem_setup.md), transmit element $`n \in \lbrace 0, 1, \dots, N_t - 1\rbrace`$ sits at $`\mathbf{p}_n = \mathbf{p}_{\text{BS}} + n d \mathbf{e}`$, where $`d`$ is the element spacing ($`d = \lambda/2`$) and $`\mathbf{e}`$ is the unit vector along the array axis.

For a far-field plane wave leaving the array at angle $`\theta`$ measured from broadside (positive toward the horizon), the projection of the element displacement $`n d \mathbf{e}`$ onto the propagation unit vector $`\mathbf{u}(\theta)`$ is $`n d \sin\theta`$. Relative to reference element $`n = 0`$, element $`n`$ is closer to the far-field node by $`n d \sin\theta`$, introducing a relative phase advance of $`+2\pi \frac{d}{\lambda} n \sin\theta`$ radians. The transmit ULA steering vector $`\mathbf{a}(\theta) \in \mathbb{C}^{N_t}`$ therefore has entries

```math
[\mathbf{a}(\theta)]_n = e^{\,j 2\pi \frac{d}{\lambda} n \sin\theta}, \qquad n = 0, 1, \dots, N_t - 1,
```

where $`\lambda = c/f_c`$ is the carrier wavelength and $`j = \sqrt{-1}`$. Because every entry has unit modulus ($`\lvert e^{j\phi}\rvert = 1`$), its squared Euclidean norm is

```math
\lVert \mathbf{a}(\theta)\rVert_2^2 = \sum_{n=0}^{N_t - 1} \left\lvert e^{\,j 2\pi \frac{d}{\lambda} n \sin\theta}\right\rvert^2 = \sum_{n=0}^{N_t - 1} 1 = N_t.
```

## Free-space path loss

For isotropic transmit and receive elements separated by distance $`r_k`$, the Friis free-space transmission equation gives the single-element power gain:

```math
\frac{P_r}{P_t} = \left(\frac{\lambda}{4\pi r_k}\right)^2.
```

Taking the positive square root defines the free-space path-loss amplitude gain $`\beta_k`$:

```math
\beta_k := \frac{\lambda}{4\pi r_k}, \qquad \beta_k^2 = \left(\frac{\lambda}{4\pi r_k}\right)^2.
```

## Rician fading model

To capture the strong geometric line-of-sight (LoS) link at mmWave ($`f_c = 30\text{ GHz}`$) alongside local multipath scattering, $`\mathbf{h}_k`$ is modeled as a Rician channel:

```math
\mathbf{h}_k = \beta_k \left(\sqrt{\frac{K}{K + 1}}\,\mathbf{h}_{k,\text{LoS}} + \sqrt{\frac{1}{K + 1}}\,\mathbf{h}_{k,\text{NLoS}}\right), \qquad k \in \mathcal{K},
```

where:

- $`K \ge 0`$ is the linear Rician $`K`$-factor, defined as the power ratio between the LoS and NLoS components ($`K = 10`$, i.e., $`10\text{ dB}`$, in our setup).
- $`\mathbf{h}_{k,\text{LoS}} = \mathbf{a}(\theta_k) \in \mathbb{C}^{N_t}`$ is the deterministic LoS steering vector at user $`k`$'s angle $`\theta_k`$ from broadside.
- $`\mathbf{h}_{k,\text{NLoS}} \sim \mathcal{CN}(\mathbf{0}, \mathbf{I}_{N_t})`$ is the scattered NLoS component, modeled as i.i.d. zero-mean circularly symmetric complex Gaussian with unit variance per antenna element and independent across users.

### Invariance to common propagation phase

A physical LoS path also carries a common scalar phase factor $`e^{j\phi_k}`$ (with $`\phi_k = -2\pi r_k/\lambda`$). Multiplying $`\mathbf{h}_k`$ by any unit-modulus scalar $`e^{j\phi_k}`$ leaves both received power and the channel outer product invariant:

```math
\left\lvert \left(e^{j\phi_k}\mathbf{h}_k\right)^H \mathbf{w}_j\right\rvert^2 = \left\lvert e^{-j\phi_k}\right\rvert^2 \left\lvert \mathbf{h}_k^H \mathbf{w}_j\right\rvert^2 = \left\lvert \mathbf{h}_k^H \mathbf{w}_j\right\rvert^2,
```

```math
\left(e^{j\phi_k}\mathbf{h}_k\right)\left(e^{j\phi_k}\mathbf{h}_k\right)^H = e^{j\phi_k} e^{-j\phi_k}\,\mathbf{h}_k\mathbf{h}_k^H = \mathbf{h}_k\mathbf{h}_k^H.
```

Hence the common propagation phase is omitted without loss of generality.

## Step-by-step power normalization proof

We verify that the average channel power gain $`\mathbb{E}\left[\lVert \mathbf{h}_k\rVert_2^2\right]`$ equals $`N_t \beta_k^2`$ for every $`K \ge 0`$. Expanding $`\lVert \mathbf{h}_k\rVert_2^2 = \mathbf{h}_k^H \mathbf{h}_k`$:

```math
\lVert \mathbf{h}_k\rVert_2^2 = \beta_k^2 \left(\frac{K}{K + 1}\lVert \mathbf{h}_{k,\text{LoS}}\rVert_2^2 + \frac{\sqrt{K}}{K + 1}\left(\mathbf{h}_{k,\text{LoS}}^H \mathbf{h}_{k,\text{NLoS}} + \mathbf{h}_{k,\text{NLoS}}^H \mathbf{h}_{k,\text{LoS}}\right) + \frac{1}{K + 1}\lVert \mathbf{h}_{k,\text{NLoS}}\rVert_2^2\right).
```

Taking the expectation over $`\mathbf{h}_{k,\text{NLoS}} \sim \mathcal{CN}(\mathbf{0}, \mathbf{I}_{N_t})`$:

1. The LoS term is deterministic with $`\lVert \mathbf{h}_{k,\text{LoS}}\rVert_2^2 = \lVert \mathbf{a}(\theta_k)\rVert_2^2 = N_t`$.
2. The cross-terms vanish because $`\mathbb{E}[\mathbf{h}_{k,\text{NLoS}}] = \mathbf{0}`$:

```math
\mathbb{E}\left[\mathbf{h}_{k,\text{LoS}}^H \mathbf{h}_{k,\text{NLoS}}\right] = \mathbf{h}_{k,\text{LoS}}^H \mathbb{E}\left[\mathbf{h}_{k,\text{NLoS}}\right] = 0.
```

3. The NLoS squared norm evaluates via trace linearity:

```math
\mathbb{E}\left[\lVert \mathbf{h}_{k,\text{NLoS}}\rVert_2^2\right] = \mathbb{E}\left[\text{tr}\left(\mathbf{h}_{k,\text{NLoS}}\mathbf{h}_{k,\text{NLoS}}^H\right)\right] = \text{tr}\left(\mathbb{E}\left[\mathbf{h}_{k,\text{NLoS}}\mathbf{h}_{k,\text{NLoS}}^H\right]\right) = \text{tr}(\mathbf{I}_{N_t}) = N_t.
```

Substituting all three terms back yields

```math
\mathbb{E}\left[\lVert \mathbf{h}_k\rVert_2^2\right] = \beta_k^2 \left(\frac{K}{K + 1} N_t + \frac{1}{K + 1} N_t\right) = \beta_k^2 \left(\frac{K + 1}{K + 1}\right) N_t = N_t \beta_k^2 = N_t \left(\frac{\lambda}{4\pi r_k}\right)^2,
```

which is independent of $`K`$.

### Limiting cases

- As $`K \to \infty`$, $`\sqrt{\frac{K}{K+1}} \to 1`$ and $`\sqrt{\frac{1}{K+1}} \to 0`$, reducing to pure LoS ($`\mathbf{h}_k = \beta_k \mathbf{a}(\theta_k)`$) and matching the link-budget numbers in [docs/item_1/01_problem_setup.md](../item_1/01_problem_setup.md).
- At $`K = 0`$, $`\mathbf{h}_k = \beta_k \mathbf{h}_{k,\text{NLoS}} \sim \mathcal{CN}(\mathbf{0}, \beta_k^2 \mathbf{I}_{N_t})`$, i.i.d. Rayleigh fading with the same average path power.

## Block-fading and CSI assumption

Stacking all user channels into $`\mathbf{H} = [\mathbf{h}_1, \dots, \mathbf{h}_{K_u}] \in \mathbb{C}^{N_t \times K_u}`$, we adopt a block-fading model: $`\mathbf{H}`$ stays constant over all $`L`$ snapshots of a frame and is drawn independently across Monte Carlo realizations. The BS is assumed to have perfect channel state information (CSI) of $`\mathbf{H}`$ at the start of each frame; imperfect CSI ($`\mathbf{h}_k = \hat{\mathbf{h}}_k + \mathbf{e}_k`$) is deferred to a later extension.
