# 2. System model

Status: **in progress** (Subitem 2.1 drafted; 2.2 to 2.6 pending).

Primary anchor: F. Liu et al., *IEEE TSP*, 2022 (point-target model and CRB derivation).  
Companion anchor for dedicated sensing streams: X. Liu et al., *IEEE TSP*, 2020; H. Hua et al., *IEEE TVT*, 2023.

All physical parameters are defined in [docs/01_problem_setup.md](01_problem_setup.md) and kept symbolic throughout the derivations.

## 2.1 Transmit signal and covariance structure

The BS is equipped with $N_t$ transmit antennas and serves $K_u$ single-antenna ground users indexed by $k \in \mathcal{K} = \{1, \dots, K_u\}$ (in our setup, $N_t = 10$ and $K_u = 4$) while simultaneously probing a single far-field point target.

Transmission takes place over a coherent processing interval (CPI), or frame, of $L$ discrete-time snapshots indexed by $l \in \{1, \dots, L\}$. Over one frame, the user channels and target geometry are assumed constant, so the precoder and sensing covariance remain fixed.

### Dual-functional transmit vector

Following X. Liu et al. (2020), the baseband transmit vector $\mathbf{x}[l] \in \mathbb{C}^{N_t}$ at snapshot $l$ superposes $K_u$ linearly precoded communication streams and an optional dedicated radar sensing signal:

$$\mathbf{x}[l] = \mathbf{W}\mathbf{s}_c[l] + \mathbf{s}_r[l] = \sum_{k=1}^{K_u} \mathbf{w}_k s_k[l] + \mathbf{s}_r[l], \qquad l = 1, \dots, L,$$

where:

- $\mathbf{W} = [\mathbf{w}_1, \dots, \mathbf{w}_{K_u}] \in \mathbb{C}^{N_t \times K_u}$ is the communication precoding matrix, and $\mathbf{w}_k \in \mathbb{C}^{N_t}$ is the beamforming vector for user $k$.
- $\mathbf{s}_c[l] = [s_1[l], \dots, s_{K_u}[l]]^T \in \mathbb{C}^{K_u}$ collects the communication data symbols at snapshot $l$, where $s_k[l] \in \mathbb{C}$ is the symbol intended for user $k$ and $(\cdot)^T$ denotes transpose.
- $\mathbf{s}_r[l] \in \mathbb{C}^{N_t}$ is the dedicated sensing waveform vector at snapshot $l$, carrying no communication data and known to the BS radar receiver.

### Statistical assumptions

The communication symbols are modeled as zero-mean, unit-power, and mutually uncorrelated across users and snapshots:

$$\mathbb{E}\!\left[\mathbf{s}_c[l]\right] = \mathbf{0}, \qquad \mathbb{E}\!\left[\mathbf{s}_c[l]\mathbf{s}_c[l]^H\right] = \mathbf{I}_{K_u},$$

where $\mathbb{E}[\cdot]$ denotes statistical expectation, $(\cdot)^H$ denotes conjugate transpose, and $\mathbf{I}_{K_u}$ is the $K_u \times K_u$ identity matrix.

The dedicated sensing signal is zero-mean, uncorrelated with the communication symbols, and characterized by a Hermitian positive semidefinite spatial covariance matrix $\mathbf{R}_s \in \mathbb{C}^{N_t \times N_t}$:

$$\mathbb{E}\!\left[\mathbf{s}_r[l]\right] = \mathbf{0}, \qquad \mathbb{E}\!\left[\mathbf{s}_r[l]\mathbf{s}_r[l]^H\right] = \mathbf{R}_s \succeq \mathbf{0}, \qquad \mathbb{E}\!\left[\mathbf{s}_c[l]\mathbf{s}_r[l]^H\right] = \mathbf{0}.$$

Setting $\mathbf{R}_s = \mathbf{0}$ reduces the transmit model directly to the communication-only precoding structure used in the point-target section of F. Liu et al. (2022). Given an optimized $\mathbf{R}_s$ of rank $r_s \le N_t$, the sensing vector can be realized as $\mathbf{s}_r[l] = \mathbf{W}_r \mathbf{u}[l]$, where $\mathbf{W}_r \in \mathbb{C}^{N_t \times r_s}$ satisfies $\mathbf{W}_r \mathbf{W}_r^H = \mathbf{R}_s$ and $\mathbf{u}[l] \in \mathbb{C}^{r_s}$ is a unit-covariance pseudo-random sequence ($\mathbb{E}[\mathbf{u}[l]\mathbf{u}[l]^H] = \mathbf{I}_{r_s}$).

### Frame matrix and transmit covariance

Stacking all $L$ snapshots into a frame matrix $\mathbf{X} = [\mathbf{x}[1], \dots, \mathbf{x}[L]] \in \mathbb{C}^{N_t \times L}$ gives

$$\mathbf{X} = \mathbf{W}\mathbf{S}_c + \mathbf{S}_r,$$

where $\mathbf{S}_c = [\mathbf{s}_c[1], \dots, \mathbf{s}_c[L]] \in \mathbb{C}^{K_u \times L}$ and $\mathbf{S}_r = [\mathbf{s}_r[1], \dots, \mathbf{s}_r[L]] \in \mathbb{C}^{N_t \times L}$.

Using the statistical assumptions above, the statistical transmit covariance matrix $\mathbf{R}_X \in \mathbb{C}^{N_t \times N_t}$ is

$$\mathbf{R}_X = \mathbb{E}\!\left[\mathbf{x}[l]\mathbf{x}[l]^H\right] = \mathbf{W}\mathbb{E}\!\left[\mathbf{s}_c[l]\mathbf{s}_c[l]^H\right]\mathbf{W}^H + \mathbb{E}\!\left[\mathbf{s}_r[l]\mathbf{s}_r[l]^H\right] = \mathbf{W}\mathbf{W}^H + \mathbf{R}_s.$$

Introducing the per-user rank-one covariance matrices $\mathbf{W}_k \triangleq \mathbf{w}_k \mathbf{w}_k^H \succeq \mathbf{0}$ ($\operatorname{rank}(\mathbf{W}_k) \le 1$), this can be written linearly in $\{\mathbf{W}_k\}_{k=1}^{K_u}$ and $\mathbf{R}_s$:

$$\mathbf{R}_X = \sum_{k=1}^{K_u} \mathbf{W}_k + \mathbf{R}_s.$$

### Large-$L$ sample covariance approximation

The radar echo over one frame depends on the finite-sample transmit covariance $\hat{\mathbf{R}}_X \triangleq \frac{1}{L}\mathbf{X}\mathbf{X}^H$. Following F. Liu et al. (2022), when $L$ is sufficiently large (and the streams are independent across snapshots or designed to be asymptotically orthogonal over the frame),

$$\frac{1}{L}\mathbf{S}_c\mathbf{S}_c^H \approx \mathbf{I}_{K_u}, \qquad \frac{1}{L}\mathbf{S}_r\mathbf{S}_r^H \approx \mathbf{R}_s, \qquad \frac{1}{L}\mathbf{S}_c\mathbf{S}_r^H \approx \mathbf{0},$$

which yields

$$\hat{\mathbf{R}}_X = \frac{1}{L}\mathbf{X}\mathbf{X}^H \approx \mathbf{R}_X = \sum_{k=1}^{K_u} \mathbf{W}_k + \mathbf{R}_s.$$

In our setup $L = 4096 \gg N_t = 10$, so this approximation is tight. It couples both communication SINR and radar CRB to the same optimization variables $(\{\mathbf{W}_k\}_{k=1}^{K_u}, \mathbf{R}_s)$.

### Total transmit power constraint

The average total power radiated across all $N_t$ transmit antennas per snapshot is bounded by the transmit power budget $P_T$:

$$\mathbb{E}\!\left[\|\mathbf{x}[l]\|_2^2\right] = \operatorname{tr}(\mathbf{R}_X) = \sum_{k=1}^{K_u} \|\mathbf{w}_k\|_2^2 + \operatorname{tr}(\mathbf{R}_s) \le P_T,$$

where $\|\cdot\|_2$ is the Euclidean norm and $\operatorname{tr}(\cdot)$ is the matrix trace.

### Role of $\mathbf{R}_s$ (spatial degrees of freedom)

Because $\operatorname{rank}(\mathbf{W}\mathbf{W}^H) \le K_u = 4 < N_t = 10$, communication beams alone span at most a 4-dimensional subspace of $\mathbb{C}^{N_t}$. Including $\mathbf{R}_s \succeq \mathbf{0}$ restores full transmit-covariance flexibility (up to rank $N_t$) when extra probing power or directional diversity is needed for the sensing constraint.
