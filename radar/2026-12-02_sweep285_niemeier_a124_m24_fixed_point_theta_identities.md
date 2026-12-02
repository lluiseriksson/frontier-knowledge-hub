# Sweep #285 — Fixed-Point Sublattices of the Niemeier Lattice $N(A_1^{24})$ under $M_{24}$ & Leech Theta Identities (`arXiv:2612.01912`)

- **Date (UTC):** 2026-12-02T09:28:57Z
- **Original author:** Titus Pavlovic ([arXiv:2612.01912](https://arxiv.org/abs/2612.01912))
- **Contribution:** `contributions/2026-12-02_niemeier-a124-m24-fixed-point-sublattices-theta-identities-and-cusp-audits` (#265)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: ac38c9108e1de245`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - Universal Lean proofs of Lemma `lemeleme` (all-even cycle shapes force $L^{N(A_1^{24}),g}=L^{\mathrm{Leech},g}$), doubly-even Golay lattice evenness, Sector-1 Leech rootlessness ($\sum n_j y_j^2\ge 24>16$), and exact root-count characterization $2\chi_g$.
  - Exact 24D Gram reconstruction, Sylvester PD, determinant, and minimal level verification on `21AB, 3B, 23AB, 15AB, 14AB, 11A`; direct lattice-vector enumeration verifying Theorem `toto` ($\Theta_{N(A_1^{24}),g}=\Theta_{\mathrm{Leech},g}+2\chi_g\eta_g$) through $q^{10}$ on 5 classes; and exact Table 3 cusp-order verification across all 11 $\chi_g>0$ classes.
