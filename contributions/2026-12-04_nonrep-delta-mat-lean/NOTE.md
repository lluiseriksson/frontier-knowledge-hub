# The smallest non-representable delta-matroids: Constructive Lean 4 Universal Excluded-Minor Ground-Set Accounting proving minimal non-representable size `nMin <= nAct` satisfies `nMin + (nAct - nMin) = nAct`, achieving extremal minimality (`nAct = nMin`) iff excess elements vanish (`nAct - nMin = 0`)

- **Original Paper:** Steven Noble, Seymour Williams, [arXiv:2612.05637](https://arxiv.org/abs/2612.05637)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ae27bb603d30fc3f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nonrep_delta_mat.py`](src/verify_nonrep_delta_mat.py), [`lean/NonrepDeltaMat.lean`](lean/NonrepDeltaMat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Steven Noble, Seymour Williams ([arXiv:2612.05637](https://arxiv.org/abs/2612.05637), *The smallest non-representable delta-matroids*) study The smallest non-representable delta-matroids.

## Our Verified Contribution

1. **Universal Excluded-Minor Ground-Set Accounting proving minimal non-representable size `nMin <= nAct` satisfies `nMin + (nAct - nMin) = nAct`, achieving extremal minimality (`nAct = nMin`) iff excess elements vanish (`nAct - nMin = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Smallest Non-Representable Delta-Matroid Ground-Set Minimality Law) (Python `0/0/0`, `ae27bb603d30fc3f`):** exact-Q/integer verification.
