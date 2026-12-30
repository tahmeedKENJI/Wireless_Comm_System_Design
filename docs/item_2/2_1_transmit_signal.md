# 2.1 Transmit signal and covariance structure

Parent: [2. System model](02_system_model.md)  
Parameters: [1. Problem setup](../item_1/01_problem_setup.md)  
Summary figure: [2_1_transmit_signal.png](../figures/item_2/2_1_transmit_signal.png)

The base station (BS) is equipped with $`N_t`$ transmit antennas and serves $`K_u`$ single-antenna ground users indexed by $`k \in \mathcal{K} = \lbrace 1, \dots, K_u\rbrace`$ (in our setup, $`N_t = 10`$ and $`K_u = 4`$) while simultaneously probing a single far-field point target.

Transmission takes place over a coherent processing interval (CPI), or frame, of $`L`$ discrete-time snapshots indexed by $`l \in \lbrace 1, \dots, L\rbrace`$. Over one frame, the user channels and target geometry are assumed constant, so the precoder and sensing covariance remain fixed.

## Dual-functional transmit vector

Following X. Liu et al. (2020), the baseband transmit vector $`\mathbf{x}[l] \in \mathbb{C}^{N_t}`$ at snapshot $`l`$ superposes $`K_u`$ linearly precoded communication streams and an optional dedicated radar sensing signal:

```math
\mathbf{x}[l] = \mathbf{W}\mathbf{s}_c[l] + \mathbf{s}_r[l] = \sum_{k=1}^{K_u} \mathbf{w}_k s_k[l] + \mathbf{s}_r[l], \qquad l = 1, \dots, L,
```

where:

- $`\mathbf{W} = [\mathbf{w}_1, \dots, \mathbf{w}_{K_u}] \in \mathbb{C}^{N_t \times K_u}`$ is the communication precoding matrix, and $`\mathbf{w}_k \in \mathbb{C}^{N_t}`$ is the beamforming vector for user $`k`$.
- $`\mathbf{s}_c[l] = [s_1[l], \dots, s_{K_u}[l]]^T \in \mathbb{C}^{K_u}`$ collects the communication data symbols at snapshot $`l`$, where $`s_k[l] \in \mathbb{C}`$ is the symbol intended for user $`k`$ and $`(\cdot)^T`$ denotes transpose.
- $`\mathbf{s}_r[l] \in \mathbb{C}^{N_t}`$ is the dedicated sensing waveform vector at snapshot $`l`$, carrying no communication data and known to the BS radar receiver.

## Statistical assumptions

The communication symbols are modeled as zero-mean, unit-power, and mutually uncorrelated across users and snapshots:

```math
\mathbb{E}\left[\mathbf{s}_c[l]\right] = \mathbf{0}, \qquad \mathbb{E}\left[\mathbf{s}_c[l]\mathbf{s}_c[l]^H\right] = \mathbf{I}_{K_u},
```

where $`\mathbb{E}[\cdot]`$ denotes statistical expectation, $`(\cdot)^H`$ denotes conjugate transpose, and $`\mathbf{I}_{K_u}`$ is the $`K_u \times K_u`$ identity matrix. Entrywise, this means $`\mathbb{E}[s_k[l] s_m[l]^*] = \delta_{km}`$, where $`\delta_{km}`$ is the Kronecker delta ($`1`$ if $`k = m`$, $`0`$ otherwise).

The dedicated sensing signal is zero-mean, uncorrelated with the communication symbols, and characterized by a Hermitian positive semidefinite spatial covariance matrix $`\mathbf{R}_s \in \mathbb{C}^{N_t \times N_t}`$:

```math
\mathbb{E}\left[\mathbf{s}_r[l]\right] = \mathbf{0}, \qquad \mathbb{E}\left[\mathbf{s}_r[l]\mathbf{s}_r[l]^H\right] = \mathbf{R}_s \succeq \mathbf{0}, \qquad \mathbb{E}\left[\mathbf{s}_c[l]\mathbf{s}_r[l]^H\right] = \mathbf{0}.
```

Setting $`\mathbf{R}_s = \mathbf{0}`$ reduces the transmit model directly to the communication-only precoding structure used in the point-target section of F. Liu et al. (2022).

### Waveform realization of $`\mathbf{R}_s`$

Given an optimized covariance matrix $`\mathbf{R}_s \succeq \mathbf{0}`$ of rank $`r_s \le N_t`$, write its factorization (e.g., via eigendecomposition $`\mathbf{R}_s = \mathbf{U}_s \boldsymbol{\Lambda}_s \mathbf{U}_s^H`$ with $`\mathbf{W}_r := \mathbf{U}_s \boldsymbol{\Lambda}_s^{1/2} \in \mathbb{C}^{N_t \times r_s}`$) so that $`\mathbf{W}_r \mathbf{W}_r^H = \mathbf{R}_s`$. Generating $`\mathbf{s}_r[l] = \mathbf{W}_r \mathbf{u}[l]`$ with a unit-covariance pseudo-random sequence $`\mathbf{u}[l] \in \mathbb{C}^{r_s}`$ satisfying $`\mathbb{E}[\mathbf{u}[l]\mathbf{u}[l]^H] = \mathbf{I}_{r_s}`$ reproduces the target covariance:

```math
\mathbb{E}\left[\mathbf{s}_r[l]\mathbf{s}_r[l]^H\right] = \mathbf{W}_r \mathbb{E}\left[\mathbf{u}[l]\mathbf{u}[l]^H\right] \mathbf{W}_r^H = \mathbf{W}_r \mathbf{I}_{r_s} \mathbf{W}_r^H = \mathbf{W}_r \mathbf{W}_r^H = \mathbf{R}_s.
```

## Derivation of the statistical transmit covariance $`\mathbf{R}_X`$

Expanding the outer product $`\mathbf{x}[l]\mathbf{x}[l]^H`$ directly from $`\mathbf{x}[l] = \mathbf{W}\mathbf{s}_c[l] + \mathbf{s}_r[l]`$ gives four terms:

```math
\mathbf{x}[l]\mathbf{x}[l]^H = \left(\mathbf{W}\mathbf{s}_c[l] + \mathbf{s}_r[l]\right)\left(\mathbf{W}\mathbf{s}_c[l] + \mathbf{s}_r[l]\right)^H
```

```math
= \mathbf{W}\mathbf{s}_c[l]\mathbf{s}_c[l]^H\mathbf{W}^H + \mathbf{W}\mathbf{s}_c[l]\mathbf{s}_r[l]^H + \mathbf{s}_r[l]\mathbf{s}_c[l]^H\mathbf{W}^H + \mathbf{s}_r[l]\mathbf{s}_r[l]^H.
```

Taking the expectation and using linearity (with deterministic $`\mathbf{W}`$):

```math
\mathbf{R}_X := \mathbb{E}\left[\mathbf{x}[l]\mathbf{x}[l]^H\right] = \mathbf{W}\underbrace{\mathbb{E}\left[\mathbf{s}_c[l]\mathbf{s}_c[l]^H\right]}_{\mathbf{I}_{K_u}}\mathbf{W}^H + \mathbf{W}\underbrace{\mathbb{E}\left[\mathbf{s}_c[l]\mathbf{s}_r[l]^H\right]}_{\mathbf{0}} + \underbrace{\mathbb{E}\left[\mathbf{s}_r[l]\mathbf{s}_c[l]^H\right]}_{\mathbf{0}}\mathbf{W}^H + \underbrace{\mathbb{E}\left[\mathbf{s}_r[l]\mathbf{s}_r[l]^H\right]}_{\mathbf{R}_s},
```

which simplifies to

```math
\mathbf{R}_X = \mathbf{W}\mathbf{W}^H + \mathbf{R}_s.
```

Because $`\mathbf{W} = [\mathbf{w}_1, \dots, \mathbf{w}_{K_u}]`$, the matrix product $`\mathbf{W}\mathbf{W}^H`$ expands as a sum of column outer products:

```math
\mathbf{W}\mathbf{W}^H = \sum_{k=1}^{K_u} \mathbf{w}_k \mathbf{w}_k^H.
```

Introducing the per-user rank-one positive semidefinite matrices $`\mathbf{W}_k := \mathbf{w}_k \mathbf{w}_k^H \succeq \mathbf{0}`$ ($`\text{rank}(\mathbf{W}_k) \le 1`$), $`\mathbf{R}_X`$ becomes linear in $`\lbrace \mathbf{W}_k\rbrace_{k=1}^{K_u}`$ and $`\mathbf{R}_s`$:

```math
\mathbf{R}_X = \sum_{k=1}^{K_u} \mathbf{W}_k + \mathbf{R}_s.
```

## Frame matrix and large-$`L`$ sample covariance approximation

Stacking all $`L`$ snapshots into a frame matrix $`\mathbf{X} = [\mathbf{x}[1], \dots, \mathbf{x}[L]] \in \mathbb{C}^{N_t \times L}`$ gives

```math
\mathbf{X} = \mathbf{W}\mathbf{S}_c + \mathbf{S}_r,
```

where $`\mathbf{S}_c = [\mathbf{s}_c[1], \dots, \mathbf{s}_c[L]] \in \mathbb{C}^{K_u \times L}`$ and $`\mathbf{S}_r = [\mathbf{s}_r[1], \dots, \mathbf{s}_r[L]] \in \mathbb{C}^{N_t \times L}`$.

The radar echo over one frame depends on the finite-sample transmit covariance $`\hat{\mathbf{R}}_X := \frac{1}{L}\mathbf{X}\mathbf{X}^H`$. Expanding $`\hat{\mathbf{R}}_X`$ into its four sample-average terms gives:

```math
\hat{\mathbf{R}}_X = \frac{1}{L}\left(\mathbf{W}\mathbf{S}_c + \mathbf{S}_r\right)\left(\mathbf{W}\mathbf{S}_c + \mathbf{S}_r\right)^H
```

```math
= \mathbf{W}\left(\frac{1}{L}\mathbf{S}_c\mathbf{S}_c^H\right)\mathbf{W}^H + \mathbf{W}\left(\frac{1}{L}\mathbf{S}_c\mathbf{S}_r^H\right) + \left(\frac{1}{L}\mathbf{S}_r\mathbf{S}_c^H\right)\mathbf{W}^H + \left(\frac{1}{L}\mathbf{S}_r\mathbf{S}_r^H\right).
```

By the law of large numbers for independent snapshots (or by designing the streams to be asymptotically orthogonal over the frame, following F. Liu et al., 2022), when $`L`$ is sufficiently large:

```math
\frac{1}{L}\mathbf{S}_c\mathbf{S}_c^H \approx \mathbf{I}_{K_u}, \qquad \frac{1}{L}\mathbf{S}_r\mathbf{S}_r^H \approx \mathbf{R}_s, \qquad \frac{1}{L}\mathbf{S}_c\mathbf{S}_r^H \approx \mathbf{0}.
```

Substituting these approximations back yields

```math
\hat{\mathbf{R}}_X = \frac{1}{L}\mathbf{X}\mathbf{X}^H \approx \mathbf{W}\mathbf{W}^H + \mathbf{R}_s = \mathbf{R}_X = \sum_{k=1}^{K_u} \mathbf{W}_k + \mathbf{R}_s.
```

In our setup $`L = 4096 \gg N_t = 10`$, so this approximation is tight. It couples both communication SINR and radar CRB to the same optimization variables $`(\lbrace \mathbf{W}_k\rbrace_{k=1}^{K_u}, \mathbf{R}_s)`$.

## Derivation of the total transmit power constraint

The average total power radiated across all $`N_t`$ transmit antennas per snapshot is $`\mathbb{E}\left[\lVert \mathbf{x}[l]\rVert_2^2\right]`$. Writing the squared Euclidean norm as a scalar trace and using the cyclic property $`\text{tr}(\mathbf{a}^H \mathbf{b}) = \text{tr}(\mathbf{b}\mathbf{a}^H)`$ together with linearity of trace and expectation:

```math
\mathbb{E}\left[\lVert \mathbf{x}[l]\rVert_2^2\right] = \mathbb{E}\left[\mathbf{x}[l]^H \mathbf{x}[l]\right] = \mathbb{E}\left[\text{tr}\left(\mathbf{x}[l]\mathbf{x}[l]^H\right)\right] = \text{tr}\left(\mathbb{E}\left[\mathbf{x}[l]\mathbf{x}[l]^H\right]\right) = \text{tr}(\mathbf{R}_X).
```

Expanding $`\text{tr}(\mathbf{R}_X)`$ via $`\mathbf{R}_X = \sum_{k=1}^{K_u} \mathbf{w}_k\mathbf{w}_k^H + \mathbf{R}_s`$ and applying $`\text{tr}(\mathbf{w}_k\mathbf{w}_k^H) = \mathbf{w}_k^H\mathbf{w}_k = \lVert \mathbf{w}_k\rVert_2^2`$:

```math
\text{tr}(\mathbf{R}_X) = \sum_{k=1}^{K_u} \text{tr}(\mathbf{W}_k) + \text{tr}(\mathbf{R}_s) = \sum_{k=1}^{K_u} \lVert \mathbf{w}_k\rVert_2^2 + \text{tr}(\mathbf{R}_s) \le P_T,
```

where $`P_T`$ is the total transmit power budget.

## Role of $`\mathbf{R}_s`$ (spatial degrees of freedom)

Because $`\text{rank}(\mathbf{W}\mathbf{W}^H) \le K_u = 4 < N_t = 10`$, communication beams alone span at most a 4-dimensional subspace of $`\mathbb{C}^{N_t}`$. Including $`\mathbf{R}_s \succeq \mathbf{0}`$ restores full transmit-covariance flexibility (up to rank $`N_t`$) when extra probing power or directional diversity is needed for the sensing constraint. *(Note: revisit and unpack the subspace/degrees-of-freedom intuition in detail later.)*
