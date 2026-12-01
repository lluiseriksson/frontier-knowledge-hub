# Radar Sweep #108 — Kim–Kitaev–Ranard Topological Phases & Extendible States (`arXiv:2611.39255`)

- **Date:** 2026-12-01
- **Target:** Isaac H. Kim, Alexei Kitaev, & Daniel Ranard, *Topological phases and extendible states* (`arXiv:2611.39255`)
- **Contribution:** [`contributions/2026-12-01_kim-kitaev-ranard-tee-sharp-peeling-fusion-twirling-and-fracton-gap/NOTE.md`](../contributions/2026-12-01_kim-kitaev-ranard-tee-sharp-peeling-fusion-twirling-and-fracton-gap/NOTE.md)
- **Key Breakthroughs:**
  1. **Sharp Thickness Constants ($c_{\mathrm{arch}}=4, c_{\mathrm{leg}}=2$) & Strict 3-Step Peeling Minimality (`Sec. 12.2`):** Replaces *"some constant $c>1$"* with exact lightcone thresholds $T_A, T_C \ge 4R + w_0$ and $W_B, H_B, W_E \ge 2R + w_0$, proves axiom-free in Lean 4 that 3 monotonicity steps are strictly minimal for the annulus $ABCE$, and formalizes the abstract circuit-invariance sandwich.
  2. **Universal Fusion-Ring Twirling Invariance (`Sec. 12.3`, `Eq. twirl_action`) & Exact Non-Abelian / Fracton Certification:** Proves $\sum_b d_b d_c N_{ab}^c = d_a d_c^2$ universally over arbitrary finite fusion rings in Lean 4, certifies exact algebraic twirling over $\mathbb{Q}, \mathbb{Q}(\sqrt{2}), \mathbb{Q}(\sqrt{5})$ across $\mathcal{D}(\mathbb{Z}_N)$, Ising, Fibonacci, non-Abelian $\mathcal{D}(S_3)$ (8 anyons, $F=1/36$), and 3D foliated fracton stacks ($F=1/4^{L_z}$ breaking deformation invariance), plus exact stabilizer Petz recovery.
  3. **Doubled Low-Distortion Collar Radius (`Sec. 5`, `Eq. distortion_bound`):** Proves $B(1/6) < 1/10$ ($>3.2\times$ tighter than `0.31`) and $B(1/3) < 9/20 < 1/2$, doubling the low-distortion collar radius from $R/6$ to $R/3$.
- **Verification:** Python `SHA256-16: 81c2e2600cc75033` (`2.78s`, `AST 0/0/0`), Lean 4.36.0 `KKRTeePeelingTwirling.lean` (6/6 theorems, 2 axiom-free, `1.62s`, `0 Classical.choice`).
