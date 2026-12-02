# Sweep #421 — Skorobogatov's Conjecture for Split Kummer Surfaces (Sec 8): Lean 4 Formalization of Rubin-Silverberg Genus-5 Curve, 3 Orthogonal Degree-4 Morphisms & Bareiss Disc(g)=2^90*3^46 (`arXiv:2612.02165`)

- **Date (UTC):** 2026-12-02T20:29:28Z
- **Original author(s):** Alexandros Konstantinou, Giorgio Navone & Harry Spencer ([arXiv:2612.02165](https://arxiv.org/abs/2612.02165))
- **Contribution:** `contributions/2026-12-02_split-kummer-surfaces-rubin-silverberg-3-morphisms-and-disc-2p90-3p46-lean` (#404)
- **Verification:** Python `0/0/0` (`5b9514a6ae66f610`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`):** proves `g(t) = 6*A_0*A_1*A_{-1}` and `g(-t)=g(t)` (`lem:rs_curve`), all three cleared-denominator degree-4 elliptic cover identities `phi_1, phi_2, phi_3 : C_d -> E_d` (`lem:rs_quotients`), all six 2-torsion factorizations (`lem:rs_H2`), and the orthogonal degree pairing `4*(a_1^2+a_2^2+a_3^2)` (`lem:rs_degree_pairing`).
  - **First-Principles Pure-`Z` Bareiss Discriminant & `F_p` Audit:** computes exact 50-digit `Disc(g) = 2^90 * 3^46` via 23x23 Bareiss Sylvester resultant (proving good reduction at all `p > 3`) plus `384` twist morphism checks across `F_5..F_19`.
