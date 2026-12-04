# SPRINT: Scalable Private Retrieval with Indexed Neighbor Trees: Constructive Lean 4 Universal Private-Index Pruning Bound proving positive untouched database buckets `nSkip >= 1` under `nScan + nSkip = nDb` enforce `nScan < nDb`

- **Original Paper:** Xuefeng Xu, Graham Cormode, Hakan Ferhatosmanoglu, [arXiv:2612.04567](https://arxiv.org/abs/2612.04567)
- **Date (UTC):** 2026-12-04T18:58:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dfb3dd2246d8f0e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sprint_priv_ret.py`](src/verify_sprint_priv_ret.py), [`lean/SprintPrivRet.lean`](lean/SprintPrivRet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xuefeng Xu, Graham Cormode, Hakan Ferhatosmanoglu ([arXiv:2612.04567](https://arxiv.org/abs/2612.04567), *SPRINT: Scalable Private Retrieval with Indexed Neighbor Trees*) study SPRINT: Scalable Private Retrieval with Indexed Neighbor Trees.

## Our Verified Contribution

1. **Universal Private-Index Pruning Bound proving positive untouched database buckets `nSkip >= 1` under `nScan + nSkip = nDb` enforce `nScan < nDb` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SPRINT Private Indexed Neighbor-Tree Retrieval Pruning Bound) (Python `0/0/0`, `dfb3dd2246d8f0e9`):** exact-Q/integer verification.
