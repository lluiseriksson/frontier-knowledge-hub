# Sweep #278 — Composition of Any Two PPT Channels Is Key Breaking: `2.764x` Gap Sharpening (`arXiv:2612.02372`)

- **Date (UTC):** 2026-12-02T08:56:01Z
- **Original authors:** Siddhartha Das, Stefan Bäuml & Karol Horodecki ([arXiv:2612.02372](https://arxiv.org/abs/2612.02372))
- **Contribution:** `contributions/2026-12-02_ppt-composition-key-breaking-276x-secret-bit-gap-sharpening-and-exact-audits` (#257)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: fa37230e7639dab9`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - **Author-notifiable `2.764x` sharpening of Theorem 1 & Theorem S1:** replacing raw four-effect eq. (719) with the paper's own optimized four-effect bound (Prop. S2 eq. 733) + 4-term Hölder + AM–GM collapses Fuchs–van de Graaf to $5(1-\epsilon)^2 \le 1 \iff \epsilon \ge 1 - 1/\sqrt{5} > 11/20$, raising the universal secret-bit trace-distance lower bound from `1/10 = 0.100` to `(1 - 1/sqrt(5))/2 ~ 0.2764 > 11/40 = 0.275`!
  - Exact rational verification of eq. (431) $J_{\Psi\circ\Phi} = (b/a)(\Phi^\top\otimes\Psi)(\Phi_b)$, Faisal's seed $\rho_* = W_8(-1/181)$ ($-1/1448$, $1267$-extendible), Vollbrecht–Wolf $\eta_d$ PPT boundary, 4D finite-horizon $\xi_p$, and Theorem 7 $(p,q)$-extendibility equivalence.
