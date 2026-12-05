# Boundary-controlled algebraic vorticity order in Shakti artificial spin ice: Constructive Lean 4 Universal Shakti-Plaquette Census proving total Shakti spin-ice plaquettes `nTot` partitioned into vorticity-ordered ground-state plaquettes `nOrd` and excited monopole/defect plaquettes `1 <= nDef` (`nOrd + nDef = nTot`) satisfies `nOrd < nTot` and `nTot - nOrd = nDef`.

- **Original Paper:** Chaeyeon Kim, Suhwan Yoo, Jeehoon Choi et al., [arXiv:2611.36877](https://arxiv.org/abs/2611.36877)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`49d441ed57b909ed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_shakti_asi_vort.py`](src/verify_shakti_asi_vort.py), [`lean/ShaktiAsiVort.lean`](lean/ShaktiAsiVort.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chaeyeon Kim, Suhwan Yoo, Jeehoon Choi et al. ([arXiv:2611.36877](https://arxiv.org/abs/2611.36877), *Boundary-controlled algebraic vorticity order in Shakti artificial spin ice*) study Boundary-controlled algebraic vorticity order in Shakti artificial spin ice.

## Our Verified Contribution

1. **Universal Shakti-Plaquette Census proving total Shakti spin-ice plaquettes `nTot` partitioned into vorticity-ordered ground-state plaquettes `nOrd` and excited monopole/defect plaquettes `1 <= nDef` (`nOrd + nDef = nTot`) satisfies `nOrd < nTot` and `nTot - nOrd = nDef`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Shakti Artificial-Spin-Ice Ground-State Plaquette vs Topological-Defect Partition) (Python `0/0/0`, `49d441ed57b909ed`):** exact-Q/integer verification.
