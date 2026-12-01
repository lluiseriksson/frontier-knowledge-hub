# Radar #38 (Sweep #35, Direct User Target) — Multi-Band Carrollian Flat-Band Classification, Exact All-$\tau$ Cross-Stitch Metrics, Geodesic-Curvature Obstructions, & 2D Clifford-Nilpotent Model (`arXiv:2611.37069v1`)

- **Date:** 2026-12-01
- **Opportunity ID:** `OPP-2026-12-01-50`
- **Contribution #:** 42 (`contributions/2026-12-01_carrollian-flat-bands-multiband-exact-geometry/`)
- **Target Paper:** Satoshi Iso, Puttarak Jai-akson, & Tomoki Ozawa, *Carrollian Flat Bands: Quantum Geometry and a Hierarchy of Immobility*, `arXiv:2611.37069v1` (`cond-mat.mes-hall`, Nov 2026).

## Assessment of `arXiv:2611.37069v1` & Original Results Proved

**Verdict: HIGH VALUE — worth extending immediately.** The core $N_b = 1$ equivalence in `arXiv:2611.37069v1` (Carrollian $\iff \Omega = 0$; ultra-local Carrollian $\iff g^{\min} = 0 \iff$ monomial disjoint-support CLSs) is mathematically sound for a single nondegenerate band, **but** we prove four sharp, exact theorems that uncover critical multi-band breakdowns, exact non-perturbative formulas, higher-order obstructions, and an explicit 2D microscopic witness:

1. **Multi-Band ($N_b \ge 2$) Breakdown & Exact Cauchy–Schwarz Classification:**
   $\|[P_0 E_a P_0, P_0 E_b P_0]\|_F^2 = 2|(P_0)_{ab}|^2((P_0)_{aa}(P_0)_{bb} - |(P_0)_{ab}|^2)$ proves ultra-locality for arbitrary $N_b \ge 1$ iff $g^{\min} = 0$ **and** $P_0$ splits into $N_b$ disjoint-support rank-1 blocks. On the minimal 3-orbital rank-2 projector $P_0 = I_3 - \frac{1}{3}\mathbf{1}\mathbf{1}^T$ ($g^{\min} \equiv 0$, $\operatorname{tr}\mathcal{F}_{xy} \equiv 0$, zero hopping):
   - 1D: $\|[\bar{N}_a, \bar{N}_b]\|_F^2 = \frac{2}{27} > 0$ (NOT ultra-local despite $g^{\min} = 0, \mathcal{F} = 0$);
   - 2D: $\mathcal{F}_{xy}^2 = \frac{1}{2187}P_0 \neq 0$ (eigenvalues $\pm\frac{\sqrt{3}}{81}$, NOT even Carrollian despite $g^{\min} = 0$ and $\operatorname{tr}\mathcal{F}_{xy} = 0$!).
2. **Exact All-$\tau$ Cross-Stitch Minimal Metrics & Embedding Optimality:**
   Inversion-odd cross-term cancellation proves $\boldsymbol{\Delta}_{\mathrm{opt}} = \mathbf{0}$ for ALL $\tau \in \mathbb{R}$; exact 1D closed form $\langle g^{\min}_{\mathrm{1D}}\rangle(\tau) = \frac{1}{2}\big(v - \frac{u+v}{2\sqrt{4\tau^4+1}}\big)$ with Catalan Taylor series $\frac{1}{2}\tau^2 + \tau^4 - \frac{1}{4}\tau^6 - \frac{5}{2}\tau^8 + \cdots$; exact 2D triangular series $\frac{3}{2}\tau^2 - 3\tau^3 + 15\tau^4 - \frac{45}{2}\tau^5 - \frac{51}{2}\tau^6 + \cdots + \frac{44121}{16}\tau^{10}$ exposing the large negative $-3\tau^3$ triangular-loop correction.
3. **Constant-Metric Non-Ultra-Local $O(q^4)$ Geodesic-Curvature Obstruction:**
   When $\Omega \equiv 0$ and $\partial_k g \equiv 0$ (killing Eq. (17)'s $O(q^2)$ gradient term), $|\Lambda_{k+q,k}|^2 = 1 - g_0 q^2 + \frac{1}{3}g_0^2(1 + \kappa_g(k)^2)q^4 + O(q^5)$; the constant-speed curve $\theta(k) = \frac{\pi}{2} + \beta\sin k$ gives $\kappa_g(0) = 0 \neq \kappa_g(\pi/2) < 0$ ($\tan(1/2) > 184/337 > 1/2$).
4. **Minimal 4-Orbital 2D Nearest-Neighbor Clifford-Nilpotent Witness (SM Sec. I & II):**
   $T_x = \sigma_+ \otimes I_2$, $T_y = \sigma_z \otimes \sigma_+$ satisfies $H(\mathbf{k})^2 \equiv 2I_4$, $[H, Q_f] \equiv 0$ for all $f$, exact plaquette non-closure $([B_x, B_y])_{\mathbf{x}+\hat{x}+\hat{y}, \mathbf{x}} = \frac{1}{2}T_x T_y \neq 0$, **$g^{\min} \equiv 0$**, $\operatorname{tr} g(\mathbf{k}) \equiv \frac{1}{2}$, $\operatorname{tr}\mathcal{F}_{xy} \equiv 0$ ($C = 0$), **and uniform-spectrum non-Abelian Berry curvature $\mathcal{F}_{xy}(\mathbf{k})^2 \equiv \frac{1}{16}P(\mathbf{k})$ everywhere on $\mathbb{T}^2$**.

## Verification Artifacts
- **Verifier:** `contributions/2026-12-01_carrollian-flat-bands-multiband-exact-geometry/src/verify_carrollian_flat_bands.py` (`python -W error`, AST-pure `0/0/0`, `SHA256-16: cb328494c963ba32`, **`OVERALL: ALL PASS`**).
- **Lean 4.36.0:** `contributions/2026-12-01_carrollian-flat-bands-multiband-exact-geometry/lean/CarrollianFlatBands.lean` (`-DwarningAsError=true`, **13/13 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
