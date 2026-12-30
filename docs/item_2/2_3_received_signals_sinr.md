# 2.3 Received communication signals and user SINR

Parent: [2. System model](02_system_model.md)  
Depends on: [2.1 Transmit signal](2_1_transmit_signal.md), [2.2 Channel model](2_2_channel_model.md)  
Summary figure: [2_3_received_signals_sinr.png](../figures/item_2/2_3_received_signals_sinr.png)

## Received signal expansion

At snapshot $`l \in \lbrace 1, \dots, L\rbrace`$, the baseband scalar signal received by single-antenna user $`k \in \mathcal{K}`$ is $`y_k[l] = \mathbf{h}_k^H \mathbf{x}[l] + n_k[l]`$. Substituting $`\mathbf{x}[l] = \sum_{j=1}^{K_u} \mathbf{w}_j s_j[l] + \mathbf{s}_r[l]`$ from Section 2.1 and separating the $`j = k`$ term from $`j \neq k`$ exposes the four physical components:

```math
y_k[l] = \mathbf{h}_k^H \left(\sum_{j=1}^{K_u} \mathbf{w}_j s_j[l] + \mathbf{s}_r[l]\right) + n_k[l]
```

```math
= \underbrace{\mathbf{h}_k^H \mathbf{w}_k s_k[l]}_{\text{desired signal}} + \underbrace{\sum_{j \in \mathcal{K} \setminus \lbrace k\rbrace} \mathbf{h}_k^H \mathbf{w}_j s_j[l]}_{\text{multi-user interference}} + \underbrace{\mathbf{h}_k^H \mathbf{s}_r[l]}_{\text{sensing interference}} + \underbrace{n_k[l]}_{\text{AWGN}},
```

where $`n_k[l] \sim \mathcal{CN}(0, \sigma_c^2)`$ is the additive white Gaussian noise (AWGN) at user $`k`$ with variance $`\sigma_c^2`$, independent of $`\mathbf{s}_c[l]`$ and $`\mathbf{s}_r[l]`$ and independent across users and snapshots.

Stacking all $`K_u`$ users vertically into $`\mathbf{y}_c[l] = [y_1[l], \dots, y_{K_u}[l]]^T`$ and across all $`L`$ snapshots yields the frame-level communication reception model:

```math
\mathbf{Y}_c = \mathbf{H}^H \mathbf{X} + \mathbf{N}_c \in \mathbb{C}^{K_u \times L},
```

where $`[\mathbf{Y}_c]_{k,l} = y_k[l]`$ and $`[\mathbf{N}_c]_{k,l} = n_k[l]`$.

## Step-by-step user SINR derivation (Type-I receiver)

Following the Type-I receiver model (H. Hua et al., 2023; X. Liu et al., 2020), user $`k`$ has no knowledge of the dedicated sensing sequence $`\mathbf{s}_r[l]`$ and treats both multi-user interference and sensing interference as noise. Because the four terms in $`y_k[l]`$ are zero-mean and mutually uncorrelated, all cross-expectations vanish, and the total received power decomposes as the sum of four individual powers:

1. **Desired signal power:** using $`\mathbb{E}[\lvert s_k[l]\rvert^2] = 1`$,

```math
P_{\text{sig},k} = \mathbb{E}\left[\left\lvert \mathbf{h}_k^H \mathbf{w}_k s_k[l]\right\rvert^2\right] = \left\lvert \mathbf{h}_k^H \mathbf{w}_k\right\rvert^2 \mathbb{E}\left[\left\lvert s_k[l]\right\rvert^2\right] = \left\lvert \mathbf{h}_k^H \mathbf{w}_k\right\rvert^2.
```

2. **Multi-user interference power:** expanding the squared sum and applying $`\mathbb{E}[s_j[l] s_m[l]^*] = \delta_{jm}`$,

```math
P_{\text{MUI},k} = \mathbb{E}\left[\left\lvert \sum_{j \neq k} \mathbf{h}_k^H \mathbf{w}_j s_j[l]\right\rvert^2\right] = \sum_{j \neq k} \sum_{m \neq k} (\mathbf{h}_k^H \mathbf{w}_j)(\mathbf{h}_k^H \mathbf{w}_m)^* \underbrace{\mathbb{E}\left[s_j[l] s_m[l]^*\right]}_{\delta_{jm}} = \sum_{j \neq k} \left\lvert \mathbf{h}_k^H \mathbf{w}_j\right\rvert^2.
```

3. **Dedicated sensing interference power:** writing the squared modulus as a quadratic form and moving the deterministic channel vector outside the expectation,

```math
P_{\text{sens},k} = \mathbb{E}\left[\left\lvert \mathbf{h}_k^H \mathbf{s}_r[l]\right\rvert^2\right] = \mathbb{E}\left[\mathbf{h}_k^H \mathbf{s}_r[l]\mathbf{s}_r[l]^H \mathbf{h}_k\right] = \mathbf{h}_k^H \mathbb{E}\left[\mathbf{s}_r[l]\mathbf{s}_r[l]^H\right] \mathbf{h}_k = \mathbf{h}_k^H \mathbf{R}_s \mathbf{h}_k.
```

4. **Receiver noise power:** $`P_{\text{noise},k} = \mathbb{E}[\lvert n_k[l]\rvert^2] = \sigma_c^2`$.

Taking the ratio of desired power to total interference-plus-noise power gives the SINR $`\gamma_k`$ of user $`k`$ at every snapshot:

```math
\gamma_k(\mathbf{W}, \mathbf{R}_s) = \frac{\left\lvert \mathbf{h}_k^H \mathbf{w}_k\right\rvert^2}{\sum_{j \neq k} \left\lvert \mathbf{h}_k^H \mathbf{w}_j\right\rvert^2 + \mathbf{h}_k^H \mathbf{R}_s \mathbf{h}_k + \sigma_c^2}, \qquad k \in \mathcal{K}.
```

Notice that $`\gamma_k`$ is independent of both the snapshot index $`l`$ and the frame length $`L`$.

## Step-by-step conversion to covariance (trace) form

Define the rank-one Hermitian channel matrix $`\mathbf{H}_k := \mathbf{h}_k \mathbf{h}_k^H \succeq \mathbf{0}`$ and recall $`\mathbf{W}_j := \mathbf{w}_j \mathbf{w}_j^H`$. Using the cyclic property of trace ($`\text{tr}(\mathbf{M}_1 \mathbf{M}_2) = \text{tr}(\mathbf{M}_2 \mathbf{M}_1)`$) on scalar quadratic forms:

```math
\left\lvert \mathbf{h}_k^H \mathbf{w}_j\right\rvert^2 = \mathbf{h}_k^H \mathbf{w}_j \mathbf{w}_j^H \mathbf{h}_k = \text{tr}\left(\mathbf{h}_k^H \mathbf{W}_j \mathbf{h}_k\right) = \text{tr}\left(\mathbf{h}_k \mathbf{h}_k^H \mathbf{W}_j\right) = \text{tr}(\mathbf{H}_k \mathbf{W}_j),
```

and identically for the sensing covariance term:

```math
\mathbf{h}_k^H \mathbf{R}_s \mathbf{h}_k = \text{tr}\left(\mathbf{h}_k^H \mathbf{R}_s \mathbf{h}_k\right) = \text{tr}\left(\mathbf{h}_k \mathbf{h}_k^H \mathbf{R}_s\right) = \text{tr}(\mathbf{H}_k \mathbf{R}_s).
```

Summing the multi-user and sensing interference terms and substituting $`\mathbf{R}_X = \sum_{j=1}^{K_u} \mathbf{W}_j + \mathbf{R}_s`$ gives:

```math
\sum_{j \neq k} \text{tr}(\mathbf{H}_k \mathbf{W}_j) + \text{tr}(\mathbf{H}_k \mathbf{R}_s) = \text{tr}\left(\mathbf{H}_k \left(\sum_{j \neq k} \mathbf{W}_j + \mathbf{R}_s\right)\right) = \text{tr}\left(\mathbf{H}_k (\mathbf{R}_X - \mathbf{W}_k)\right).
```

The user SINR therefore rewrites in terms of $`(\lbrace \mathbf{W}_j\rbrace, \mathbf{R}_X)`$ as:

```math
\gamma_k(\lbrace \mathbf{W}_j\rbrace, \mathbf{R}_X) = \frac{\text{tr}(\mathbf{H}_k \mathbf{W}_k)}{\text{tr}(\mathbf{H}_k (\mathbf{R}_X - \mathbf{W}_k)) + \sigma_c^2}.
```

## Linearization of the SINR constraint

For any fixed positive SINR target $`\Gamma > 0`$, the constraint $`\gamma_k \ge \Gamma`$ has a strictly positive denominator ($`\ge \sigma_c^2 > 0`$). Multiplying both sides by the denominator preserves the inequality:

```math
\text{tr}(\mathbf{H}_k \mathbf{W}_k) \ge \Gamma \left(\text{tr}(\mathbf{H}_k \mathbf{R}_X) - \text{tr}(\mathbf{H}_k \mathbf{W}_k) + \sigma_c^2\right).
```

Dividing by $`\Gamma > 0`$ and grouping terms in $`\mathbf{W}_k`$ and $`\mathbf{R}_X`$ on the left-hand side:

```math
\frac{1}{\Gamma}\text{tr}(\mathbf{H}_k \mathbf{W}_k) \ge \text{tr}(\mathbf{H}_k \mathbf{R}_X) - \text{tr}(\mathbf{H}_k \mathbf{W}_k) + \sigma_c^2
```

```math
\iff \left(1 + \frac{1}{\Gamma}\right)\text{tr}(\mathbf{H}_k \mathbf{W}_k) - \text{tr}(\mathbf{H}_k \mathbf{R}_X) \ge \sigma_c^2, \qquad k \in \mathcal{K}.
```

This inequality is linear (affine) in the matrix variables $`(\mathbf{W}_k, \mathbf{R}_X)`$ and feeds directly into the semidefinite relaxation (SDR) formulation in item 3.
