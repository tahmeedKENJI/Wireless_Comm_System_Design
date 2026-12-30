# 2.4.4 Echo SNR derivation (per snapshot and whole frame)

Parent: [2.4 Radar echo model](2_4_radar_echo_model.md)  
Top file: [2. System model](02_system_model.md)

Starting from the radar echo model $`\mathbf{y}_r[l] = \alpha\,\mathbf{a}_r(\theta_T)\mathbf{a}_t(\theta_T)^H \mathbf{x}[l] + \mathbf{z}_r[l]`$ with $`\mathbf{z}_r[l] \sim \mathcal{CN}(\mathbf{0}, \sigma_r^2 \mathbf{I}_{N_r})`$, we derive both the per-snapshot echo SNR and the whole-frame echo SNR explicitly using matched filtering.

## Step 1: Spatial matched filtering (per-snapshot echo SNR)

At snapshot $`l`$, all $`N_r`$ receive antennas observe the echo along the known steering vector $`\mathbf{a}_r(\theta_T)`$ with squared norm $`\lVert \mathbf{a}_r(\theta_T)\rVert_2^2 = N_r`$. Define the unit-norm spatial matched filter:

```math
\mathbf{u}_r := \frac{\mathbf{a}_r(\theta_T)}{\sqrt{N_r}}, \qquad \lVert \mathbf{u}_r\rVert_2^2 = \frac{\mathbf{a}_r(\theta_T)^H \mathbf{a}_r(\theta_T)}{N_r} = 1.
```

Applying $`\mathbf{u}_r^H`$ to $`\mathbf{y}_r[l]`$ coherently combines the $`N_r`$ receive elements:

```math
y_{\text{comb}}[l] = \mathbf{u}_r^H \mathbf{y}_r[l] = \alpha \left(\frac{\mathbf{a}_r(\theta_T)^H \mathbf{a}_r(\theta_T)}{\sqrt{N_r}}\right)\mathbf{a}_t(\theta_T)^H \mathbf{x}[l] + \mathbf{u}_r^H \mathbf{z}_r[l]
```

```math
= \alpha\sqrt{N_r}\,\mathbf{a}_t(\theta_T)^H \mathbf{x}[l] + \tilde{z}[l],
```

where $`\tilde{z}[l] := \mathbf{u}_r^H \mathbf{z}_r[l]`$.

### Combined signal power

Taking the expectation of the squared signal magnitude and using $`\mathbb{E}[\mathbf{x}[l]\mathbf{x}[l]^H] = \mathbf{R}_X`$:

```math
P_{r,\text{sig}} = \mathbb{E}\left[\left\lvert \alpha\sqrt{N_r}\,\mathbf{a}_t(\theta_T)^H \mathbf{x}[l]\right\rvert^2\right] = \lvert \alpha\rvert^2 N_r\,\mathbb{E}\left[\mathbf{a}_t(\theta_T)^H \mathbf{x}[l]\mathbf{x}[l]^H \mathbf{a}_t(\theta_T)\right]
```

```math
= \lvert \alpha\rvert^2 N_r\,\mathbf{a}_t(\theta_T)^H \mathbf{R}_X \mathbf{a}_t(\theta_T).
```

### Combined noise power

Because $`\mathbf{z}_r[l] \sim \mathcal{CN}(\mathbf{0}, \sigma_r^2 \mathbf{I}_{N_r})`$ and $`\lVert \mathbf{u}_r\rVert_2^2 = 1`$:

```math
P_{r,\text{noise}} = \mathbb{E}\left[\left\lvert \mathbf{u}_r^H \mathbf{z}_r[l]\right\rvert^2\right] = \mathbf{u}_r^H \mathbb{E}\left[\mathbf{z}_r[l]\mathbf{z}_r[l]^H\right] \mathbf{u}_r = \sigma_r^2 \mathbf{u}_r^H \mathbf{I}_{N_r} \mathbf{u}_r = \sigma_r^2.
```

Dividing signal power by noise power gives the **per-snapshot echo SNR**:

```math
\text{SNR}_{r,\text{snap}} = \frac{P_{r,\text{sig}}}{P_{r,\text{noise}}} = \frac{\lvert \alpha\rvert^2 N_r\,\mathbf{a}_t(\theta_T)^H \mathbf{R}_X \mathbf{a}_t(\theta_T)}{\sigma_r^2}.
```

## Step 2: Temporal matched filtering (whole-frame echo SNR)

Stacking $`y_{\text{comb}}[l]`$ across all $`L`$ snapshots of a frame into a row vector $`\mathbf{y}_{\text{comb}}^T = [y_{\text{comb}}[1], \dots, y_{\text{comb}}[L]] \in \mathbb{C}^{1 \times L}`$:

```math
\mathbf{y}_{\text{comb}}^T = \alpha\sqrt{N_r}\,\mathbf{a}_t(\theta_T)^H \mathbf{X} + \tilde{\mathbf{z}}^T,
```

where $`\tilde{\mathbf{z}} \sim \mathcal{CN}(\mathbf{0}, \sigma_r^2 \mathbf{I}_L)`$ because $`\mathbf{z}_r[l]`$ is temporally white.

Define the known waveform row vector $`\mathbf{v}^H := \mathbf{a}_t(\theta_T)^H \mathbf{X} \in \mathbb{C}^{1 \times L}`$ (known at the monostatic BS because $`\mathbf{X}`$ is its own transmitted frame) and the unit-norm temporal matched filter:

```math
\mathbf{q} := \frac{\mathbf{v}}{\lVert \mathbf{v}\rVert_2} \in \mathbb{C}^{L}, \qquad \lVert \mathbf{q}\rVert_2^2 = 1.
```

Multiplying $`\mathbf{y}_{\text{comb}}^T`$ on the right by $`\mathbf{q}`$ yields the coherent frame statistic:

```math
y_{\text{frame}} = \mathbf{y}_{\text{comb}}^T \mathbf{q} = \alpha\sqrt{N_r}\,\mathbf{v}^H \left(\frac{\mathbf{v}}{\lVert \mathbf{v}\rVert_2}\right) + \tilde{\mathbf{z}}^T \mathbf{q} = \alpha\sqrt{N_r}\,\lVert \mathbf{v}\rVert_2 + \tilde{z}_{\text{frame}}.
```

### Frame signal and noise power

The squared signal magnitude is

```math
\left\lvert \alpha\sqrt{N_r}\,\lVert \mathbf{v}\rVert_2\right\rvert^2 = \lvert \alpha\rvert^2 N_r (\mathbf{v}^H \mathbf{v}) = \lvert \alpha\rvert^2 N_r\,\mathbf{a}_t(\theta_T)^H (\mathbf{X}\mathbf{X}^H) \mathbf{a}_t(\theta_T),
```

while the filtered noise variance remains

```math
\mathbb{E}\left[\left\lvert \tilde{\mathbf{z}}^T \mathbf{q}\right\rvert^2\right] = \sigma_r^2 \lVert \mathbf{q}\rVert_2^2 = \sigma_r^2.
```

Applying the large-$`L`$ approximation $`\mathbf{X}\mathbf{X}^H \approx L\mathbf{R}_X`$ from Section 2.1 gives the **whole-frame echo SNR**:

```math
\text{SNR}_{r,\text{frame}} = \frac{\lvert \alpha\rvert^2 N_r\,\mathbf{a}_t(\theta_T)^H (\mathbf{X}\mathbf{X}^H) \mathbf{a}_t(\theta_T)}{\sigma_r^2} \approx \frac{L\,\lvert \alpha\rvert^2 N_r\,\mathbf{a}_t(\theta_T)^H \mathbf{R}_X \mathbf{a}_t(\theta_T)}{\sigma_r^2} = L \cdot \text{SNR}_{r,\text{snap}}.
```

## Step 3: Verification against link budget (dedicated target beam)

For a single beam aimed directly at the drone using all transmit power $`P_T`$, the transmit covariance is $`\mathbf{R}_X = \frac{P_T}{N_t}\mathbf{a}_t(\theta_T)\mathbf{a}_t(\theta_T)^H`$ (check: $`\text{tr}(\mathbf{R}_X) = \frac{P_T}{N_t}\lVert \mathbf{a}_t(\theta_T)\rVert_2^2 = P_T`$). Substituting into $`\mathbf{a}_t^H \mathbf{R}_X \mathbf{a}_t`$:

```math
\mathbf{a}_t(\theta_T)^H \mathbf{R}_X \mathbf{a}_t(\theta_T) = \frac{P_T}{N_t}\left(\mathbf{a}_t(\theta_T)^H \mathbf{a}_t(\theta_T)\right)^2 = \frac{P_T}{N_t} N_t^2 = N_t P_T.
```

This yields

```math
\text{SNR}_{r,\text{snap}} = \frac{P_T \lvert \alpha\rvert^2 N_t N_r}{\sigma_r^2}, \qquad \text{SNR}_{r,\text{frame}} = \frac{L P_T \lvert \alpha\rvert^2 N_t N_r}{\sigma_r^2}.
```

With our parameters from [docs/item_1/01_problem_setup.md](../item_1/01_problem_setup.md) ($`P_T = 30\text{ dBm}`$, $`\sigma_r^2 = -87\text{ dBm}`$, $`N_t = N_r = 10`$, $`\sigma_{\text{rcs}} = 0.1\text{ m}^2`$, $`r_T = 103.1\text{ m}`$, $`L = 4096`$), this evaluates to $`-26.5\text{ dB}`$ per snapshot and $`+9.6\text{ dB}`$ over the full frame, matching `scripts/geometry_check.py`.
