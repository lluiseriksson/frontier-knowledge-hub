# Search Pathology Diagnosis for Automated Discovery: Constructive Lean 4 Universal Search-Budget Reclamation proving eliminating `k >= 1` (`k <= nWaste`) pathological search rollouts strictly raises productive exploration `nProd + k > nProd` under fixed total budget `(nProd + k) + (nWaste - k) = nProd + nWaste`

- **Original Paper:** Alistair Cheong Liang Chuen, Zerui Chen, Soham Raychaudhuri, Seungone Kim, Young-Jun Lee, Dongyeop Kang, [arXiv:2612.05687](https://arxiv.org/abs/2612.05687)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a4e5cd913ccbe328`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_search_path_diag.py`](src/verify_search_path_diag.py), [`lean/SearchPathDiag.lean`](lean/SearchPathDiag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alistair Cheong Liang Chuen, Zerui Chen, Soham Raychaudhuri, Seungone Kim, Young-Jun Lee, Dongyeop Kang ([arXiv:2612.05687](https://arxiv.org/abs/2612.05687), *Search Pathology Diagnosis for Automated Discovery*) study Search Pathology Diagnosis for Automated Discovery.

## Our Verified Contribution

1. **Universal Search-Budget Reclamation proving eliminating `k >= 1` (`k <= nWaste`) pathological search rollouts strictly raises productive exploration `nProd + k > nProd` under fixed total budget `(nProd + k) + (nWaste - k) = nProd + nWaste` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Automated-Discovery Search-Pathology Budget-Waste Conservation) (Python `0/0/0`, `a4e5cd913ccbe328`):** exact-Q/integer verification.
