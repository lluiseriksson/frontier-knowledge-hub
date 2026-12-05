# Deterministic Multiphoton Entanglement Towards Fault Tolerance: Constructive Lean 4 Universal Split Conservation proving heralded multiphoton cluster yield `pSuc` and fiber/coupling photon loss `1 <= pLoss` (`pSuc + pLoss = pTot`) satisfies `pSuc < nTot` and `nTot - pSuc = pLoss`

- **Original Paper:** Bálint Sárközi, Ming Lai Chan, Beatrice Polacchi et al., [arXiv:2611.40634](https://arxiv.org/abs/2611.40634)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e182215af09614db`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_det_mphot_ftqc.py`](src/verify_det_mphot_ftqc.py), [`lean/DetMphotFtqc.lean`](lean/DetMphotFtqc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bálint Sárközi, Ming Lai Chan, Beatrice Polacchi et al. ([arXiv:2611.40634](https://arxiv.org/abs/2611.40634), *Deterministic Multiphoton Entanglement Towards Fault Tolerance*) study Deterministic Multiphoton Entanglement Towards Fault Tolerance.

## Our Verified Contribution

1. **Universal Split Conservation proving heralded multiphoton cluster yield `pSuc` and fiber/coupling photon loss `1 <= pLoss` (`pSuc + pLoss = pTot`) satisfies `pSuc < nTot` and `nTot - pSuc = pLoss` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Deterministic Multiphoton Cluster-State Generation Success-vs-Loss Partition) (Python `0/0/0`, `e182215af09614db`):** exact-Q/integer verification.
