# Polytope Measure of Genuine Multipartite Entanglement: Universal 6-Variable Eq. (16)/Matrix-Tree Unification, Calculus-Free Degree-3 SOS Proof of $|\mathrm{HS}_4\rangle$ Optimality, Heron Identity, and Exact All-$n$ GHZ Ratios

## Original Author Attribution & Provenance

- **Source paper:** Masoud Gharahi (Jagiellonian University, Kraków), *"Polytope Measure of Genuine Multipartite Entanglement"*, [arXiv:2612.02394](https://arxiv.org/abs/2612.02394) (2026).
- **Original author's core contributions (strictly credited to Masoud Gharahi):**
  - Definition of the entropy base polytope $\mathcal{P}_\psi = \{x \in \mathcal{L}_n : |x(I)| \le \mathcal{E}_\psi(I)\}$ and volume-root GME measure $\mathcal{G}_n(\psi) = \Vol_{n-1}(\mathcal{P}_\psi)^{1/(n-1)}$, LOCC monotonicity via Minkowski linearity + Brunn–Minkowski, tripartite Heron relation, quadripartite cubic volume formula (`eq:four-volume`), entanglement-network spanning-tree theorem (`eq:network-volume`), AME saturation, and $|\mathrm{HS}_4\rangle$ maximizer.

## Our Formally Verified Unifications & Calculus-Free Proofs (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal Polynomial Unification of Eq. (16) and the Matrix-Tree Eq. (17) (`k4_cycle_network_eq16_equals_16_spanning_trees`):**
   Verified identically across all 6 edge weights $(w_{12}, w_{13}, w_{14}, w_{23}, w_{24}, w_{34})$ of $K_4$ (all `16` spanning trees and reduced Laplacian $\det L_\Gamma^{(r)}$) that Gharahi's quadripartite cubic polynomial (`eq:four-volume`) equals $16 \sum_{\tau \in \mathcal{T}(K_4)} \prod_{e\in\tau} w_e$ identically, and formally proved the exact 4-variable weighted 4-cycle polynomial identity in Lean 4.36.0 — certifying the iso-concurrence network separation (`128` vs `160`).
2. **Calculus-Free Positive Degree-3 SOS Proof of Symmetric-Cut / $|\mathrm{HS}_4\rangle$ Optimality (`higuchi_sudbery_cubic_jensen_sos`):**
   Proved the exact positive degree-3 SOS factorization
   $$9(a^3 + b^3 + c^3) - (a + b + c)^3 = (4a + 4b + c)(a - b)^2 + (4b + 4c + a)(b - c)^2 + (4c + 4a + b)(c - a)^2 \ge 0$$
   for all $a, b, c \ge 0$, with equality **if and only if** $a = b = c$ (for $a + b + c > 0$). Applied to $u_I = 2 - t_I$, this certifies without calculus that symmetric balanced cuts $t_{12} = t_{13} = t_{14} = \bar{t}$ uniquely maximize $\mathcal{G}_4^3 = \frac{32}{3} - \frac{4}{3}\sum (2 - t_I)^3$, proving the sharp $|\mathrm{HS}_4\rangle$ bound directly from $\bar{t} \le t_*$.
3. **Tripartite Heron Volume Identity, Symmetric 4-Party Formula & All-$n$ Normalized GHZ Ratios (`tripartite_heron_volume_identity`, `symmetric_four_party_volume_formula`, `table1_iso_concurrence_and_ghz_ratios_exact`):**
   Formally proved the tripartite Heron identity $\mathcal{G}_3(\psi)^2 = 16\sqrt{3}\,A_{\mathrm{H}}(\sqrt{s_1}, \sqrt{s_2}, \sqrt{s_3})^2$, the symmetric 4-party volume collapse (`AME_4`: `32/3`, $|\mathrm{Cl}_4\rangle$: `28/3`, $|\mathrm{GHZ}_4\rangle$: `20/3`, $|\Phi^+\rangle^{\otimes 2}$: `0`), and the exact all-$n$ normalized GHZ ratio sequence $\widehat{\mathcal{G}}_n(\mathrm{GHZ}_n)^{n-1} = \frac{\binom{2n-2}{n-1}}{\sum_{j=0}^{\lfloor n/2\rfloor}(-1)^j\binom{n}{j}(n-2j)^{n-1}}$ (`n=2: 1`, `n=3: 1`, `n=4: 5/8`, `n=5: 7/23`, `n=6: 21/176`).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_polytope_gme_measure_sharp.py`](src/verify_polytope_gme_measure_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 1e816bd4767637d8`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/PolytopeGMESharp.lean`](lean/PolytopeGMESharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
