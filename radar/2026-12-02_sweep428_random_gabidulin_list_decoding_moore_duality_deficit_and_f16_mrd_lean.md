# Sweep #428 — Random Gabidulin Codes Achieve List Decoding Capacity over Arbitrary Base Fields: Lean 4 List Deficit, Orthogonal Duality, Moore Identity & Exhaustive [4,2]_{F_16} MRD Cert (`arXiv:2612.01276`)

- **Date (UTC):** 2026-12-02T20:29:28Z
- **Original author(s):** Chen Yuan & Ruiqi Zhu ([arXiv:2612.01276](https://arxiv.org/abs/2612.01276))
- **Contribution:** `contributions/2026-12-02_random-gabidulin-list-decoding-moore-duality-deficit-and-f16-mrd-lean` (#411)
- **Verification:** Python `0/0/0` (`117d5ad4a8440fe0`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves the Section 3 rank-nullity list-decoding deficit `sum dim V_i >= N + L*(k + A)`, ZERO-AXIOM orthogonal-complement duality `(V_1 + V_2)^perp = V_1^perp cap V_2^perp` (`lem:orthogonal-complements`), `2x2` Moore factorization `a*b^{m+1} - b*a^{m+1} = a*b*(b^m - a^m)`, and exhaustive `[4, 2]_{F_{16}}` MRD certification across all `255` nonzero codewords (`d_R >= 3`).
  - **First-Principles `F_{16}` Finite-Field Audit:** verifies exact Moore product formula on ALL `455` triples (`420` indep, `35` dep), `lem:linearized-poly` on all `35` 2D subspaces, exact `[4, 2]_{F_{16}}` rank weight distribution `[(0,1), (3,225), (4,30)]`, and `1,225` orthogonal-duality pairs.
