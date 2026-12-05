# Cycle #472 — arXiv:2611.35614 (`One-phase models for chemically active droplets`)

**Authors:** Harald Garcke, Kei Fong Lam, Robert Nürnberg, Andrea Signori
**Source:** [arXiv:2611.35614](https://arxiv.org/abs/2611.35614) (`GLNS_OOL3_v22.tex`)

## Key Findings & Independent Verification

1. **Exact Polynomial Interpolants, $C^1$ Source Gluing & Matched Asymptotic Parameter Extraction (`sec:2`, `eq:631-635`):**
   - Verified over $\mathbb{Q}[r]$ that the quartic double-well $\psi(r) = \frac{1}{4}(1-r^2)^2$ ($\psi(\pm 1)=\psi'(\pm 1)=0$, $\psi''(\pm 1)=2$) and interpolants $\hat G_1(r) = \frac{3}{4}(r+1)^2-\frac{1}{4}(r+1)^3$, $\hat G_2(r) = -\frac{1}{4}(1-r^2)(r-1)$, $\hat G_3(r) = -\frac{1}{4}(1-r^2)(r+1)$, $\hat G_4(r) = 2\psi(r)$ satisfy all boundary & derivative matching constraints (`ass:G:1`–`ass:G:2`), guaranteeing $S_\varepsilon \in C^1(\mathbb{R})$ at $r_c = 1$ and $r_c = 1/2$, with $\hat G_1'(r) = \frac{3}{4}(1-r^2) \ge 0$ on $[-1, 1]$.
   - Independently re-derived the macroscopic sharp-interface parameters (`Eqs. 631–635`) via exact rational integration of $\hat S_2(\phi_0(z))$ along the inner sech/tanh profile $dz = \frac{\sqrt{2}\,dr}{1-r^2}$: surface tension $\sigma = \frac{2\sqrt{2}}{3}\beta = 2\alpha$, $\rho_\pm = K_\pm/(2\beta)$, and interfacial reaction rate $S_I = \frac{1}{\sqrt{2}}(K_+ - K_- + \frac{4}{3}L)$.
2. **Spherical-Harmonic Dispersion Spectrum, Translation Invariance & Cubic Stabilization (`sec:linstab`):**
   - Proved exact factorization $-(d-1)(1 + \frac{\zeta_{\ell, d}}{d-1}) = (\ell - 1)(\ell + d - 1)$ for both $d = 2$ ($\zeta_{\ell,2} = -\ell^2$) and $d = 3$ ($\zeta_{\ell,3} = -\ell(\ell+1)$), showing exact cancellation of the plus-phase $\ell = 1$ translation mode (`Eq. decay` + stationary condition $\mathcal{H}^+(q^*) = 0$) in both $d=2$ and $d=3$ (noting line `2371` mentions only $d=2$, though the same algebraic identity kills $\ell=1$ in $d=3$).
   - Verified the modified Bessel log-derivative sandwich $\frac{\ell}{q} < \frac{\mathbb{I}_\ell'(q)}{\mathbb{I}_\ell(q)} < \frac{\ell}{q} + \frac{q}{2\ell+d}$ via exact truncated series in pure `Fraction` arithmetic across $d \in \{2,3\}$, $\ell \in \{0,\dots,5\}$, and rational $q \in \{1/2, 1, 3/2, 2, 3\}$.
   - Confirmed high-mode stabilization ($-\alpha \ell^3 / (q^*)^3$ dominates linear $S_I \ell$ in both models) and the flux-sign reversal contrast: $S_I > 0$ destabilizes the plus-phase ($\mathbb{I}_\ell'/\mathbb{I}_\ell > 0$) whereas $S_I < 0$ destabilizes the confined minus-phase ($G_\ell < 0$).
3. **Minor Reference / Index Audit (`lines 2290, 2434, 2450`):**
   - Noted Eqs. `(2290)` & `(2434)` evaluate `-\alpha \frac{d-1}{r^2}` while restricting `{on r=q^*}` (vs `(q^*)^2` in `(2451)`), and highlighted how finite-domain Neumann confinement $r=R$ distinguishes minus-phase translation perturbations from unconstrained plus-phase droplets.
