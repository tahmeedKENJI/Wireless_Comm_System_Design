# 2.5 Cramér-Rao bound (CRB) derivation for target angle $`\theta_T`$

Parent: [2. System model](02_system_model.md)  
Depends on: [2.1 Transmit signal](2_1_transmit_signal.md), [2.4 Radar echo model](2_4_radar_echo_model.md)  
Summary figure: [2_5_crb_derivation.png](../figures/item_2/2_5_crb_derivation.png)

We derive the Cramér-Rao bound on unbiased estimation of the target angle $`\theta_T`$ from the frame-level radar echo $`\mathbf{Y}_r = \alpha\,\mathbf{A}(\theta_T)\mathbf{X} + \mathbf{Z}_r`$, following F. Liu et al. (2022). Every intermediate step from the vectorized likelihood to the Schur complement and centered-ULA equivalence is retained below.

## Step 1: Unknown parameter vector and vectorized observation

Because the complex reflection coefficient $`\alpha = \alpha_R + j\alpha_I`$ (with $`\alpha_R := \text{Re}(\alpha)`$ and $`\alpha_I := \text{Im}(\alpha)`$) is an unknown deterministic nuisance parameter, the real unknown parameter vector is

```math
\boldsymbol{\xi} = \begin{bmatrix} \theta_T \\ \alpha_R \\ \alpha_I \end{bmatrix} \in \mathbb{R}^3.
```

Vectorizing $`\mathbf{Y}_r`$ by stacking its $`L`$ columns yields

```math
\tilde{\mathbf{y}}_r := \text{vec}(\mathbf{Y}_r) = \underbrace{\alpha\,\text{vec}(\mathbf{A}(\theta_T)\mathbf{X})}_{\boldsymbol{\mu}(\boldsymbol{\xi})} + \underbrace{\text{vec}(\mathbf{Z}_r)}_{\tilde{\mathbf{z}}_r} \in \mathbb{C}^{N_r L},
```

where $`\tilde{\mathbf{z}}_r \sim \mathcal{CN}(\mathbf{0}, \sigma_r^2 \mathbf{I}_{N_r L})`$. Therefore $`\tilde{\mathbf{y}}_r \sim \mathcal{CN}(\boldsymbol{\mu}(\boldsymbol{\xi}), \sigma_r^2 \mathbf{I}_{N_r L})`$.

## Step 2: Steering-vector, response-matrix, and mean derivatives

Differentiating each entry $`[\mathbf{a}(\theta)]_n = e^{\,j 2\pi \frac{d}{\lambda} n \sin\theta}`$ ($`n = 0, \dots, N - 1`$) with respect to $`\theta`$ (in radians) by the chain rule:

```math
\frac{\partial [\mathbf{a}(\theta)]_n}{\partial \theta} = \left(j 2\pi \frac{d}{\lambda} n \cos\theta\right) e^{\,j 2\pi \frac{d}{\lambda} n \sin\theta} = j 2\pi \frac{d}{\lambda} \cos\theta \cdot n \,[\mathbf{a}(\theta)]_n.
```

Collecting all $`N`$ entries in matrix form defines the diagonal index matrix $`\mathbf{D}_N := \text{diag}(0, 1, \dots, N - 1)`$:

```math
\dot{\mathbf{a}}(\theta) := \frac{\partial \mathbf{a}(\theta)}{\partial \theta} = j 2\pi \frac{d}{\lambda} \cos\theta\,\mathbf{D}_N\,\mathbf{a}(\theta).
```

Applying the product rule to $`\mathbf{A}(\theta_T) = \mathbf{a}_r(\theta_T)\mathbf{a}_t(\theta_T)^H`$ yields

```math
\dot{\mathbf{A}}(\theta_T) := \frac{\partial \mathbf{A}(\theta_T)}{\partial \theta_T} = \dot{\mathbf{a}}_r(\theta_T)\mathbf{a}_t(\theta_T)^H + \mathbf{a}_r(\theta_T)\dot{\mathbf{a}}_t(\theta_T)^H.
```

Writing $`\mathbf{A} := \mathbf{A}(\theta_T)`$ and $`\dot{\mathbf{A}} := \dot{\mathbf{A}}(\theta_T)`$ for brevity, the partial derivatives of $`\boldsymbol{\mu}(\boldsymbol{\xi}) = (\alpha_R + j\alpha_I)\,\text{vec}(\mathbf{A}\mathbf{X})`$ with respect to the three real parameters are:

```math
\frac{\partial \boldsymbol{\mu}}{\partial \theta_T} = \alpha\,\text{vec}(\dot{\mathbf{A}}\mathbf{X}), \qquad \frac{\partial \boldsymbol{\mu}}{\partial \alpha_R} = \text{vec}(\mathbf{A}\mathbf{X}), \qquad \frac{\partial \boldsymbol{\mu}}{\partial \alpha_I} = j\,\text{vec}(\mathbf{A}\mathbf{X}).
```

## Step 3: Fisher Information Matrix (Slepian-Bangs formula)

For a circularly symmetric complex Gaussian vector $`\tilde{\mathbf{y}}_r \sim \mathcal{CN}(\boldsymbol{\mu}(\boldsymbol{\xi}), \mathbf{C})`$ whose covariance $`\mathbf{C} = \sigma_r^2 \mathbf{I}_{N_r L}`$ does not depend on $`\boldsymbol{\xi}`$, the Slepian-Bangs formula gives the $`(p, q)`$ entry of the $`3 \times 3`$ Fisher Information Matrix (FIM) $`\mathbf{J}(\boldsymbol{\xi})`$:

```math
[\mathbf{J}(\boldsymbol{\xi})]_{p,q} = \frac{2}{\sigma_r^2}\,\text{Re}\left\lbrace \left(\frac{\partial \boldsymbol{\mu}}{\partial \xi_p}\right)^H \left(\frac{\partial \boldsymbol{\mu}}{\partial \xi_q}\right)\right\rbrace, \qquad p, q \in \lbrace 1, 2, 3\rbrace.
```

Partition $`\mathbf{J}(\boldsymbol{\xi})`$ into the parameter of interest $`\theta_T`$ and the nuisance vector $`\boldsymbol{\alpha} = [\alpha_R, \alpha_I]^T`$:

```math
\mathbf{J}(\boldsymbol{\xi}) = \begin{bmatrix} J_{\theta\theta} & \mathbf{J}_{\theta\alpha} \\ \mathbf{J}_{\theta\alpha}^T & \mathbf{J}_{\alpha\alpha} \end{bmatrix},
```

where $`J_{\theta\theta} \in \mathbb{R}`$, $`\mathbf{J}_{\theta\alpha} \in \mathbb{R}^{1 \times 2}`$, and $`\mathbf{J}_{\alpha\alpha} \in \mathbb{R}^{2 \times 2}`$.

### Useful trace identity

For any two matrices $`\mathbf{M}_1, \mathbf{M}_2 \in \mathbb{C}^{N_r \times L}`$, the inner product of their vectorizations equals the Frobenius inner product:

```math
\text{vec}(\mathbf{M}_1)^H \text{vec}(\mathbf{M}_2) = \sum_{i=1}^{N_r}\sum_{l=1}^{L} [\mathbf{M}_1]_{i,l}^* [\mathbf{M}_2]_{i,l} = \text{tr}(\mathbf{M}_1^H \mathbf{M}_2) = \text{tr}(\mathbf{M}_2 \mathbf{M}_1^H).
```

We apply this identity together with $`\mathbf{X}\mathbf{X}^H \approx L\mathbf{R}_X`$ to evaluate all three FIM blocks explicitly.

### Block 1: Evaluation of $`J_{\theta\theta}`$

Substituting $`\frac{\partial\boldsymbol{\mu}}{\partial\theta_T} = \alpha\,\text{vec}(\dot{\mathbf{A}}\mathbf{X})`$:

```math
\left(\frac{\partial \boldsymbol{\mu}}{\partial \theta_T}\right)^H \left(\frac{\partial \boldsymbol{\mu}}{\partial \theta_T}\right) = \alpha^* \alpha\,\text{vec}(\dot{\mathbf{A}}\mathbf{X})^H \text{vec}(\dot{\mathbf{A}}\mathbf{X}) = \lvert \alpha\rvert^2\,\text{tr}\left(\dot{\mathbf{A}}\mathbf{X}\mathbf{X}^H\dot{\mathbf{A}}^H\right) \approx L \lvert \alpha\rvert^2\,\text{tr}(\dot{\mathbf{A}}\mathbf{R}_X\dot{\mathbf{A}}^H).
```

Because $`\mathbf{R}_X \succeq \mathbf{0}`$, $`\dot{\mathbf{A}}\mathbf{R}_X\dot{\mathbf{A}}^H \succeq \mathbf{0}`$, so its trace is real and non-negative. Taking $`\frac{2}{\sigma_r^2}\text{Re}\lbrace \cdot\rbrace`$ yields

```math
J_{\theta\theta} = \frac{2 L \lvert \alpha\rvert^2}{\sigma_r^2}\,\text{tr}(\dot{\mathbf{A}}\mathbf{R}_X\dot{\mathbf{A}}^H).
```

### Block 2: Evaluation of $`\mathbf{J}_{\alpha\alpha}`$

Evaluate each of the four entries of $`\mathbf{J}_{\alpha\alpha}`$ using $`\frac{\partial\boldsymbol{\mu}}{\partial\alpha_R} = \text{vec}(\mathbf{A}\mathbf{X})`$ and $`\frac{\partial\boldsymbol{\mu}}{\partial\alpha_I} = j\,\text{vec}(\mathbf{A}\mathbf{X})`$:

1. $`(1,1)`$ entry ($`\alpha_R, \alpha_R`$):

```math
[\mathbf{J}_{\alpha\alpha}]_{1,1} = \frac{2}{\sigma_r^2}\,\text{Re}\left\lbrace \text{vec}(\mathbf{A}\mathbf{X})^H \text{vec}(\mathbf{A}\mathbf{X})\right\rbrace = \frac{2}{\sigma_r^2}\,\text{tr}(\mathbf{A}\mathbf{X}\mathbf{X}^H\mathbf{A}^H) \approx \frac{2L}{\sigma_r^2}\,\text{tr}(\mathbf{A}\mathbf{R}_X\mathbf{A}^H).
```

2. $`(2,2)`$ entry ($`\alpha_I, \alpha_I`$): since $`(j)^* j = (-j)(j) = 1`$,

```math
[\mathbf{J}_{\alpha\alpha}]_{2,2} = \frac{2}{\sigma_r^2}\,\text{Re}\left\lbrace (-j)(j)\,\text{vec}(\mathbf{A}\mathbf{X})^H \text{vec}(\mathbf{A}\mathbf{X})\right\rbrace = \frac{2L}{\sigma_r^2}\,\text{tr}(\mathbf{A}\mathbf{R}_X\mathbf{A}^H).
```

3. Off-diagonal entries ($`\alpha_R, \alpha_I`$ and $`\alpha_I, \alpha_R`$): because $`\text{tr}(\mathbf{A}\mathbf{R}_X\mathbf{A}^H)`$ is purely real, multiplying by $`j`$ makes it purely imaginary, so its real part is zero:

```math
[\mathbf{J}_{\alpha\alpha}]_{1,2} = \frac{2}{\sigma_r^2}\,\text{Re}\left\lbrace j\,\text{tr}(\mathbf{A}\mathbf{X}\mathbf{X}^H\mathbf{A}^H)\right\rbrace = 0, \qquad [\mathbf{J}_{\alpha\alpha}]_{2,1} = [\mathbf{J}_{\alpha\alpha}]_{1,2} = 0.
```

Collecting all four entries gives a scalar multiple of the $`2 \times 2`$ identity:

```math
\mathbf{J}_{\alpha\alpha} = \frac{2 L}{\sigma_r^2}\,\text{tr}(\mathbf{A}\mathbf{R}_X\mathbf{A}^H)\,\mathbf{I}_2.
```

### Block 3: Evaluation of $`\mathbf{J}_{\theta\alpha}`$

Define the complex scalar $`z := \alpha^*\,\text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)`$. Evaluating the two entries of $`\mathbf{J}_{\theta\alpha} = [[\mathbf{J}_{\theta\alpha}]_{1,1},\, [\mathbf{J}_{\theta\alpha}]_{1,2}]`$:

1. First entry ($`\theta_T, \alpha_R`$):

```math
[\mathbf{J}_{\theta\alpha}]_{1,1} = \frac{2}{\sigma_r^2}\,\text{Re}\left\lbrace \alpha^*\,\text{vec}(\dot{\mathbf{A}}\mathbf{X})^H \text{vec}(\mathbf{A}\mathbf{X})\right\rbrace = \frac{2}{\sigma_r^2}\,\text{Re}\left\lbrace \alpha^*\,\text{tr}(\mathbf{A}\mathbf{X}\mathbf{X}^H\dot{\mathbf{A}}^H)\right\rbrace \approx \frac{2L}{\sigma_r^2}\,\text{Re}\lbrace z\rbrace.
```

2. Second entry ($`\theta_T, \alpha_I`$): using $`\text{Re}\lbrace j z\rbrace = -\text{Im}\lbrace z\rbrace`$,

```math
[\mathbf{J}_{\theta\alpha}]_{1,2} = \frac{2}{\sigma_r^2}\,\text{Re}\left\lbrace j\alpha^*\,\text{tr}(\mathbf{A}\mathbf{X}\mathbf{X}^H\dot{\mathbf{A}}^H)\right\rbrace \approx \frac{2L}{\sigma_r^2}\,\text{Re}\lbrace j z\rbrace = -\frac{2L}{\sigma_r^2}\,\text{Im}\lbrace z\rbrace.
```

Therefore

```math
\mathbf{J}_{\theta\alpha} = \frac{2 L}{\sigma_r^2}\begin{bmatrix} \text{Re}\left\lbrace \alpha^*\,\text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)\right\rbrace & -\text{Im}\left\lbrace \alpha^*\,\text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)\right\rbrace \end{bmatrix}.
```

## Step 4: Closed-form $`\text{CRB}(\theta_T)`$ via Schur complement

For a partitioned invertible matrix $`\mathbf{J} = \begin{bmatrix} J_{\theta\theta} & \mathbf{J}_{\theta\alpha} \\ \mathbf{J}_{\theta\alpha}^T & \mathbf{J}_{\alpha\alpha} \end{bmatrix}`$, the block-matrix inversion formula gives the $`(1,1)`$ entry of $`\mathbf{J}^{-1}`$ as the reciprocal of the Schur complement (the Equivalent Fisher Information $`J_{\text{eff}}(\theta_T)`$):

```math
\text{CRB}(\theta_T) = \left[\mathbf{J}(\boldsymbol{\xi})^{-1}\right]_{1,1} = \left(J_{\theta\theta} - \mathbf{J}_{\theta\alpha}\mathbf{J}_{\alpha\alpha}^{-1}\mathbf{J}_{\theta\alpha}^T\right)^{-1} = \frac{1}{J_{\text{eff}}(\theta_T)}.
```

Because $`\mathbf{J}_{\alpha\alpha}`$ is a scalar multiple of $`\mathbf{I}_2`$, its inverse is immediate:

```math
\mathbf{J}_{\alpha\alpha}^{-1} = \frac{\sigma_r^2}{2L\,\text{tr}(\mathbf{A}\mathbf{R}_X\mathbf{A}^H)}\,\mathbf{I}_2.
```

Next, compute the squared norm $`\mathbf{J}_{\theta\alpha}\mathbf{J}_{\theta\alpha}^T`$ using $`(\text{Re}\lbrace z\rbrace)^2 + (-\text{Im}\lbrace z\rbrace)^2 = \lvert z\rvert^2`$:

```math
\mathbf{J}_{\theta\alpha}\mathbf{J}_{\theta\alpha}^T = \left(\frac{2L}{\sigma_r^2}\right)^2 \left[\left(\text{Re}\lbrace z\rbrace\right)^2 + \left(-\text{Im}\lbrace z\rbrace\right)^2\right] = \left(\frac{2L}{\sigma_r^2}\right)^2 \lvert z\rvert^2.
```

Substituting $`\lvert z\rvert^2 = \lvert \alpha^*\rvert^2 \left\lvert \text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)\right\rvert^2 = \lvert \alpha\rvert^2 \left\lvert \text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)\right\rvert^2`$ shows that the unknown phase $`\angle\alpha`$ cancels identically:

```math
\mathbf{J}_{\theta\alpha}\mathbf{J}_{\alpha\alpha}^{-1}\mathbf{J}_{\theta\alpha}^T = \left(\frac{2L}{\sigma_r^2}\right)^2 \lvert \alpha\rvert^2 \left\lvert \text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)\right\rvert^2 \cdot \frac{\sigma_r^2}{2L\,\text{tr}(\mathbf{A}\mathbf{R}_X\mathbf{A}^H)} = \frac{2L\lvert \alpha\rvert^2}{\sigma_r^2}\,\frac{\left\lvert \text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)\right\rvert^2}{\text{tr}(\mathbf{A}\mathbf{R}_X\mathbf{A}^H)}.
```

Subtracting this from $`J_{\theta\theta}`$ gives the Equivalent Fisher Information:

```math
J_{\text{eff}}(\theta_T) = \frac{2L\lvert \alpha\rvert^2}{\sigma_r^2}\left(\text{tr}(\dot{\mathbf{A}}\mathbf{R}_X\dot{\mathbf{A}}^H) - \frac{\left\lvert \text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)\right\rvert^2}{\text{tr}(\mathbf{A}\mathbf{R}_X\mathbf{A}^H)}\right).
```

Inverting $`J_{\text{eff}}(\theta_T)`$ yields the general closed-form CRB:

```math
\text{CRB}(\theta_T) = \frac{\sigma_r^2}{2 L \lvert \alpha\rvert^2}\left(\text{tr}(\dot{\mathbf{A}}\mathbf{R}_X\dot{\mathbf{A}}^H) - \frac{\left\lvert \text{tr}(\mathbf{A}\mathbf{R}_X\dot{\mathbf{A}}^H)\right\rvert^2}{\text{tr}(\mathbf{A}\mathbf{R}_X\mathbf{A}^H)}\right)^{-1}.
```

## Step 5: Reference-point invariance and centered-ULA form (F. Liu et al., 2022, Eq. (19))

### Why the phase reference point does not change $`\text{CRB}(\theta_T)`$

Shifting the array phase reference from $`n = 0, \dots, N - 1`$ to the geometric center $`n_c = n - \frac{N - 1}{2}`$ defines the centered steering vector $`\mathbf{a}_c(\theta)`$ with entries

```math
[\mathbf{a}_c(\theta)]_n = e^{\,j 2\pi \frac{d}{\lambda} n_c \sin\theta} = e^{-j \phi_0(\theta)} [\mathbf{a}(\theta)]_n, \qquad \phi_0(\theta) := \pi \frac{d}{\lambda}(N - 1)\sin\theta.
```

For colocated identical arrays ($`N_t = N_r`$), $`\mathbf{A}_c(\theta_T) = \mathbf{a}_c(\theta_T)\mathbf{a}_c(\theta_T)^H = e^{-j\phi_0} e^{+j\phi_0} \mathbf{a}(\theta_T)\mathbf{a}(\theta_T)^H = \mathbf{A}(\theta_T)`$ directly; even if $`N_t \neq N_r`$, the extra scalar phase $`e^{j\psi(\theta_T)}`$ is absorbed into the unknown nuisance phase $`\angle\alpha`$. Because the Schur complement accounts for the unknown $`\alpha`$, both indexings produce the exact same $`\text{CRB}(\theta_T)`$.

### Orthogonality property in centered coordinates

In centered coordinates, $`\dot{\mathbf{a}}_c(\theta) = j 2\pi \frac{d}{\lambda}\cos\theta\,\mathbf{D}_c\,\mathbf{a}_c(\theta)`$ where $`\mathbf{D}_c = \text{diag}\left(-\frac{N-1}{2}, \dots, +\frac{N-1}{2}\right)`$. Taking the inner product $`\mathbf{a}_c^H \dot{\mathbf{a}}_c`$:

```math
\mathbf{a}_c(\theta)^H \dot{\mathbf{a}}_c(\theta) = j 2\pi \frac{d}{\lambda}\cos\theta \sum_{n=0}^{N-1} n_c \left\lvert [\mathbf{a}_c(\theta)]_n\right\rvert^2 = j 2\pi \frac{d}{\lambda}\cos\theta \sum_{n=0}^{N-1} \left(n - \frac{N - 1}{2}\right) = 0,
```

because the symmetric indices sum to zero.

### Simplifying the three trace terms

Using $`\mathbf{A}_c = \mathbf{a}_c \mathbf{a}_c^H`$, $`\dot{\mathbf{A}}_c = \dot{\mathbf{a}}_c \mathbf{a}_c^H + \mathbf{a}_c \dot{\mathbf{a}}_c^H`$, $`\lVert \mathbf{a}_c\rVert_2^2 = N_r`$, and $`\mathbf{a}_c^H \dot{\mathbf{a}}_c = \dot{\mathbf{a}}_c^H \mathbf{a}_c = 0`$, apply the cyclic property of trace to each of the three trace terms:

1. **First trace ($`\mathbf{A}_c\mathbf{R}_X\mathbf{A}_c^H`$):**

```math
\text{tr}(\mathbf{A}_c \mathbf{R}_X \mathbf{A}_c^H) = \text{tr}\left(\mathbf{a}_c \mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c \mathbf{a}_c^H\right) = (\mathbf{a}_c^H \mathbf{a}_c)(\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c) = N_r\,(\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c).
```

2. **Second trace ($`\dot{\mathbf{A}}_c \mathbf{R}_X \dot{\mathbf{A}}_c^H`$):** expanding all four terms of $`(\dot{\mathbf{a}}_c\mathbf{a}_c^H + \mathbf{a}_c\dot{\mathbf{a}}_c^H)\mathbf{R}_X(\mathbf{a}_c\dot{\mathbf{a}}_c^H + \dot{\mathbf{a}}_c\mathbf{a}_c^H)`$:

```math
\text{tr}(\dot{\mathbf{A}}_c \mathbf{R}_X \dot{\mathbf{A}}_c^H) = (\dot{\mathbf{a}}_c^H \dot{\mathbf{a}}_c)(\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c) + \underbrace{(\mathbf{a}_c^H \dot{\mathbf{a}}_c)}_{0}(\mathbf{a}_c^H \mathbf{R}_X \dot{\mathbf{a}}_c) + \underbrace{(\dot{\mathbf{a}}_c^H \mathbf{a}_c)}_{0}(\dot{\mathbf{a}}_c^H \mathbf{R}_X \mathbf{a}_c) + (\mathbf{a}_c^H \mathbf{a}_c)(\dot{\mathbf{a}}_c^H \mathbf{R}_X \dot{\mathbf{a}}_c)
```

```math
= \lVert \dot{\mathbf{a}}_c\rVert_2^2\,(\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c) + N_r\,(\dot{\mathbf{a}}_c^H \mathbf{R}_X \dot{\mathbf{a}}_c).
```

3. **Third trace ($`\mathbf{A}_c \mathbf{R}_X \dot{\mathbf{A}}_c^H`$):**

```math
\text{tr}(\mathbf{A}_c \mathbf{R}_X \dot{\mathbf{A}}_c^H) = \text{tr}\left(\mathbf{a}_c\mathbf{a}_c^H \mathbf{R}_X (\mathbf{a}_c\dot{\mathbf{a}}_c^H + \dot{\mathbf{a}}_c\mathbf{a}_c^H)\right) = \underbrace{(\dot{\mathbf{a}}_c^H \mathbf{a}_c)}_{0}(\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c) + (\mathbf{a}_c^H \mathbf{a}_c)(\mathbf{a}_c^H \mathbf{R}_X \dot{\mathbf{a}}_c) = N_r\,(\mathbf{a}_c^H \mathbf{R}_X \dot{\mathbf{a}}_c).
```

Substituting all three simplified traces into the general CRB expression cancels one factor of $`N_r`$ in the fraction and recovers F. Liu et al. (2022, Eq. (19)):

```math
\text{CRB}(\theta_T) = \frac{\sigma_r^2}{2 L \lvert \alpha\rvert^2}\left(\lVert \dot{\mathbf{a}}_c\rVert_2^2\,(\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c) + N_r\,(\dot{\mathbf{a}}_c^H \mathbf{R}_X \dot{\mathbf{a}}_c) - \frac{N_r\left\lvert \mathbf{a}_c^H \mathbf{R}_X \dot{\mathbf{a}}_c\right\rvert^2}{\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c}\right)^{-1}.
```

## Step 6: Sanity checks and physical properties

- **Scaling:** $`\text{CRB}(\theta_T) \propto \frac{\sigma_r^2}{L \lvert \alpha\rvert^2 P_T}`$ and is completely independent of $`\angle\alpha`$.
- **Angular dependence:** Because $`\dot{\mathbf{a}}(\theta_T) \propto \cos\theta_T`$, $`\text{CRB}(\theta_T) \propto 1 / \cos^2\theta_T`$. For our drone at $`\theta_T = +21.0^\circ`$, $`\cos^2(21.0^\circ) \approx 0.872`$, close to broadside peak sensitivity.
- **Beamforming and rank intuition:** Non-zero target illumination ($`\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c > 0`$) is required for a finite CRB. The first term ($`\lVert \dot{\mathbf{a}}_c\rVert_2^2\,\mathbf{a}_c^H \mathbf{R}_X \mathbf{a}_c`$) captures receive-array angular resolution, while the remaining two terms are non-negative by Cauchy-Schwarz (zero for any rank-1 $`\mathbf{R}_X`$, strictly positive when $`\mathbf{R}_X`$ has rank $`\ge 2`$ spanning both $`\mathbf{a}_c`$ and $`\dot{\mathbf{a}}_c`$).
- **Convexity hook for item 3:** Because $`\text{CRB}(\theta_T)`$ depends on $`\mathbf{R}_X`$ only through three linear trace terms, the constraint $`\text{CRB}(\theta_T) \le \Gamma_s`$ converts directly into a convex $`2 \times 2`$ linear matrix inequality (LMI) via Schur complement in item 3.
