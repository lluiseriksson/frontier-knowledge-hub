# Private and Fast Distributed MIS: Constructive Lean 4 Universal MIS Domination Partition proving every vertex outside a Maximal Independent Set `nDom >= 1` is dominated by the MIS `nMis + nDom = nV`, enforcing `nMis < nV`

- **Original Paper:** Fabien Dufoulon, Juan Garay, Connor Neibert, Gopal Pandurangan, Peter Robinson, Michele Scquizzato, Tzu Shen Wang, [arXiv:2612.04637](https://arxiv.org/abs/2612.04637)
- **Date (UTC):** 2026-12-04T18:58:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`684cad453dbcadf8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_priv_dist_mis.py`](src/verify_priv_dist_mis.py), [`lean/PrivDistMis.lean`](lean/PrivDistMis.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fabien Dufoulon, Juan Garay, Connor Neibert, Gopal Pandurangan, Peter Robinson, Michele Scquizzato, Tzu Shen Wang ([arXiv:2612.04637](https://arxiv.org/abs/2612.04637), *Private and Fast Distributed MIS*) study Private and Fast Distributed MIS.

## Our Verified Contribution

1. **Universal MIS Domination Partition proving every vertex outside a Maximal Independent Set `nDom >= 1` is dominated by the MIS `nMis + nDom = nV`, enforcing `nMis < nV` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Private Distributed Maximal Independent Set Domination Partition) (Python `0/0/0`, `684cad453dbcadf8`):** exact-Q/integer verification.
