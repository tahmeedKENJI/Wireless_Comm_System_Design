# 1. Problem setup

Status: **complete** (revisitable later if needed). Sections 1 to 7 are fixed.

## 1. Scenario

The scene is a 2D vertical slice: $`x`$ is ground distance and $`y`$ is height, both in metres. A monostatic BS on a 75 m mast serves four single-antenna users on the ground, spaced 50 m apart, and senses one drone.

![System model](../figures/system_model.svg)

| Node | Position $`(x, y)`$ (m) |
|---|---|
| BS (array reference element) | $`(0, 75)`$ |
| User 1 | $`(50, 0)`$ |
| User 2 | $`(100, 0)`$ |
| User 3 | $`(150, 0)`$ |
| User 4 | $`(200, 0)`$ |
| Sensing target (drone) | $`(100, 50)`$ |

### Why 2D

The first version of the scene was 3D: BS at the origin, users at $`(150,150,0)`$, $`(150,300,0)`$, $`(300,150,0)`$, $`(300,300,0)`$ and a target at $`(150,0,150)`$. Two problems came out of it:

1. Users 1 and 4 lay on the same ray from the BS. In the far field their line-of-sight (LoS) channels were parallel, so no beamformer could separate them spatially.
2. A uniform linear array (ULA) measures only one angle, the angle between the arrival direction and the array axis. Directions on the same cone around the axis look identical. Depending on the axis, the target collided with users 1 and 4 (axis along $`x`$), or all four users collided with each other (axis along $`z`$).

Since a ULA resolves only one angle anyway, the scene was reduced to a single plane.

## 2. Array geometry and orientation

| Quantity | Symbol | Value |
|---|---|---|
| Transmit elements | $`N_t`$ | 10 |
| Receive elements | $`N_r`$ | 10 |
| Array type | | ULA; transmit and receive arrays colocated at the BS (monostatic) |
| Element spacing | $`d`$ | $`\lambda/2 = 5`$ mm |
| Element pattern | | Isotropic |
| Mechanical downtilt | $`\delta`$ | $`35^\circ`$ |

Element $`n`$ sits at

```math
\mathbf{p}_n = \mathbf{p}_{\text{BS}} + n\, d\, \mathbf{e}, \qquad n = 0, 1, \dots, N-1,
```

where $`\mathbf{p}_{\text{BS}} = [0, 75]^T`$ is the reference element, $`N`$ is the number of elements, and $`\mathbf{e} = [\sin\delta, \cos\delta]^T`$ is the unit vector along the array axis. The axis is tilted $`\delta`$ away from vertical, so broadside (the direction perpendicular to the axis, where beams are narrowest) points $`\delta`$ below horizontal.

All five nodes lie between $`14^\circ`$ and $`56^\circ`$ below horizontal, so $`\delta = 35^\circ`$ places broadside near the middle of that span. Let $`\theta_k`$ be the angle of node $`k`$ measured from broadside, positive toward the horizon. The array sees node $`k`$ only through the spatial frequency $`\sin\theta_k`$.

| Node | Distance $`r_k`$ (m) | Angle below horizontal | $`\theta_k`$ | $`\sin\theta_k`$ |
|---|---|---|---|---|
| U1 | 90.1 | 56.3° | −21.3° | −0.363 |
| U2 | 125.0 | 36.9° | −1.9° | −0.033 |
| U3 | 167.7 | 26.6° | +8.4° | +0.147 |
| U4 | 213.6 | 20.6° | +14.4° | +0.249 |
| Drone | 103.1 | 14.0° | +21.0° | +0.358 |

The steering vector $`\mathbf{a}(\theta) \in \mathbb{C}^{N}`$ has entries $`[\mathbf{a}(\theta)]_n = e^{\,j 2\pi \frac{d}{\lambda} n \sin\theta}`$, where $`\lambda`$ is the wavelength and $`j = \sqrt{-1}`$.

Separability check: define the LoS correlation $`\rho_{ik} = \lvert \mathbf{a}(\theta_i)^H \mathbf{a}(\theta_k) \rvert / N`$, where $`(\cdot)^H`$ is the conjugate transpose. $`\rho_{ik} = 1`$ means the two nodes are indistinguishable and $`\rho_{ik} = 0`$ means they are perfectly separable. With $`\delta = 35^\circ`$:

- The worst user pair is U3–U4 at $`\rho = 0.62`$. Seen from a 75 m mast, distant ground users bunch together in angle: U3 and U4 are only $`6^\circ`$ apart.
- U4 is also close to the drone in angle ($`6.6^\circ`$ apart), with $`\rho = 0.59`$.
- No downtilt between $`20^\circ`$ and $`49^\circ`$ brings the worst pair below $`0.61`$; a vertical array ($`\delta = 0^\circ`$) gives $`0.66`$. The bunching comes from the geometry, not the tilt, so $`\delta = 35^\circ`$ is kept.

Further checks:

- **No mirror ambiguity.** A ULA in 2D confuses a direction with its mirror image across the array axis. That mirror side is behind the mast, where there are no nodes.
- **Far field holds.** The Rayleigh distance is $`d_{\text{R}} = 2D^2/\lambda = 0.405`$ m, where $`D = (N-1)d`$ is the array aperture. The nearest node is 90 m away.
- **Narrowband holds.** The time a wavefront takes to cross the aperture is $`D/c = 0.15`$ ns ($`c`$ is the speed of light), much shorter than the sample duration $`1/B = 10`$ ns. There is no beam squint.

## 3. RF parameters

| Quantity | Symbol | Value |
|---|---|---|
| Carrier frequency | $`f_c`$ | 30 GHz |
| Wavelength | $`\lambda = c/f_c`$ | 10 mm |
| Bandwidth | $`B`$ | 100 MHz |
| Noise figure | $`F`$ | 7 dB |
| Noise power | $`\sigma^2`$ | $`-174\ \text{dBm/Hz} + 10\log_{10}B + F \approx -87`$ dBm |
| Transmit power budget (total) | $`P_T`$ | 30 dBm |

User receivers and the BS radar receiver have separate noise powers, $`\sigma_c^2`$ and $`\sigma_r^2`$. Both are set to $`\sigma^2`$ for now, but they stay separate symbols in the model.

## 4. Channels and CSI

- **User channels:** Rician, with an LoS part from the geometry above plus a scattered (NLoS) part. The path loss is free space, with amplitude gain $`\lambda / (4\pi r_k)`$, where $`r_k`$ is the distance to user $`k`$.
- **CSI:** perfect at the BS. Imperfect CSI (true channel $`\mathbf{h}_k = \hat{\mathbf{h}}_k + \mathbf{e}_k`$, where $`\hat{\mathbf{h}}_k`$ is the BS's estimate and $`\mathbf{e}_k`$ is the error) is a later extension.
- **Users:** single antenna each.

## 5. Target and radar

- Point target in the far field, stationary over one frame.
- The parameter to estimate is the target angle $`\theta_T`$. The complex reflection coefficient $`\alpha`$ (which bundles RCS, round-trip path loss and phase) is an unknown nuisance parameter.
- The BS has a rough prior on $`\theta_T`$ (tracking phase), which the CRB needs because it is evaluated at the true angle.
- Ignored: clutter, ground reflections, echoes from users, the ground-bounce path to the drone.
- Transmit-to-receive self-interference at the BS is assumed perfectly suppressed.

## 6. Signal structure and metrics

- Narrowband, single carrier. OFDM is out of scope for now.
- Linear, fully digital precoding: four user streams plus optional dedicated sensing streams.
- Dedicated sensing streams are **not** cancelled at the users; they count as interference.
- **Snapshots per frame $`L`$:** one snapshot is one transmitted sample vector $`\mathbf{x}[l] \in \mathbb{C}^{N_t}`$, where $`l`$ is the time index. A frame is $`\mathbf{X} = [\mathbf{x}[1], \dots, \mathbf{x}[L]] \in \mathbb{C}^{N_t \times L}`$, over which the target is assumed fixed. The CRB scales roughly as $`1/L`$. The sample covariance $`\mathbf{R}_X = \frac{1}{L}\mathbf{X}\mathbf{X}^H`$ is the quantity the design shapes.
- **Communication metric:** the SINR $`\gamma_k`$ of user $`k`$, with interference treated as noise.
- **Sensing metric:** $`\text{CRB}(\theta_T)`$, the lower bound on the mean squared error of any unbiased estimator of $`\theta_T`$.

## 7. Adopted channel and simulation parameters

Adopted from the anchor literature (F. Liu et al., 2022; X. Liu et al., 2020) and the link budget below. All quantities stay symbolic in the analytical derivations and can be revisited later.

| Quantity | Symbol | Value | Rationale |
|---|---|---|---|
| Rician K-factor | $`K`$ | 10 dB ($`K = 10`$ linear) | Strong LoS, typical at mmWave |
| NLoS component | $`\mathbf{h}_{k,\text{NLoS}}`$ | i.i.d. $`\mathcal{CN}(\mathbf{0}, \mathbf{I}_{N_t})`$ | Standard baseline in multiuser ISAC beamforming; geometric clusters later if needed |
| Monte Carlo realizations | $`N_{\text{MC}}`$ | 100 | Standard for SDP-based ISAC sweeps (scalable to 500–1000 for final plots) |
| Drone RCS | $`\sigma_{\text{rcs}}`$ | 0.1 m² | Typical small drone at mmWave (0.01 to 0.1 m²) |
| Snapshots per frame | $`L`$ | 4096 ($`\approx 41\ \mu\text{s}`$) | Lifts radar SNR to $`+9.6`$ dB and justifies the large-$`L`$ covariance approximation |
| Main plots | | min SINR vs. $`\Gamma_s`$; min SINR vs. $`P_T`$; comm-only and sensing-only baselines | Matches the SINR–CRB trade-off evaluation in F. Liu et al. (2022) |

### Link budget

Free space, $`P_T = 30`$ dBm, $`\sigma^2 = -87`$ dBm, 10 dB array gain at the transmitter (and another 10 dB at the radar receiver). Reproduce with `python scripts/geometry_check.py`.

| Link | SNR |
|---|---|
| User 1 (nearest) | 25.9 dB |
| User 4 (farthest) | 18.4 dB |

| Drone RCS | Radar SNR per snapshot | After $`L = 256`$ | After $`L = 4096`$ |
|---|---|---|---|
| 1 m² | −16.5 dB | 7.6 dB | 19.6 dB |
| 0.1 m² | −26.5 dB | −2.4 dB | 9.6 dB |
| 0.01 m² | −36.5 dB | −12.4 dB | −0.4 dB |

The communication links are comfortable. Sensing is the bottleneck because the round-trip path loss grows as $`r^4`$.

## Notes carried forward to item 3 (formulation)

- The problem needs **one** objective. The two standard versions are:
  - **(P1)** maximize $`\min_k \gamma_k`$ subject to $`\text{CRB}(\theta_T) \le \Gamma_s`$ and the power limit, where $`\Gamma_s`$ is the worst acceptable accuracy.
  - **(P2)** minimize $`\text{CRB}(\theta_T)`$ subject to $`\gamma_k \ge \Gamma_c`$ for all $`k`$ and the power limit, where $`\Gamma_c`$ is the minimum SINR.
- Sweeping the threshold in either version traces the same SINR–CRB trade-off curve. (P1) is the proposed main problem. A minimum-SINR constraint inside (P1) is redundant.
- Candidate constraints, with $`\mathbf{R}_X = \mathbf{W}\mathbf{W}^H + \mathbf{R}_s`$, where $`\mathbf{W} = [\mathbf{w}_1, \dots, \mathbf{w}_4]`$ stacks the user precoders and $`\mathbf{R}_s`$ is the covariance of the dedicated sensing signal:
  - Total power $`\text{tr}(\mathbf{R}_X) \le P_T`$, where $`\text{tr}`$ is the trace. *Use.*
  - $`\mathbf{R}_s \succeq \mathbf{0}`$ (positive semidefinite). *Use; it is structural.*
  - Per-antenna power $`[\mathbf{R}_X]_{n,n} = P_T / N_t`$. *Variant.*
  - Minimum radar echo SNR at the target. *To discuss.*
  - Sidelobe or leakage limits toward users or toward the target. *Optional.*
  - Constant modulus or PAPR. *Later, only if $`\mathbf{X}`$ is designed directly.*
