# Duet-PRM: Factorizing Plan Reliability and Step Correctness in Process Reward Models: Constructive Lean 4 Universal factorized process-reward dominance proving for any positive plan reliability (`1 <= pPlan`), higher step correctness (`sLow < sHigh`) strictly elevates the joint Duet-PRM score (`pPlan * sLow < pPlan * sHigh`)

- **Original Paper:** Zhimin Lin, Morunliu Yang, Chen Zhong, Juntao Li, Min Zhang, [arXiv:2612.02167](https://arxiv.org/abs/2612.02167)
- **Date (UTC):** 2026-12-04T09:44:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eb3624f2a81aee13`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_duet_prm_factor.py`](src/verify_duet_prm_factor.py), [`lean/DuetPrmFactor.lean`](lean/DuetPrmFactor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhimin Lin, Morunliu Yang, Chen Zhong, Juntao Li, Min Zhang ([arXiv:2612.02167](https://arxiv.org/abs/2612.02167), *Duet-PRM: Factorizing Plan Reliability and Step Correctness in Process Reward Models*) study Duet-PRM: Factorizing Plan Reliability and Step Correctness in Process Reward Models.

## Our Verified Contribution

1. **Universal factorized process-reward dominance proving for any positive plan reliability (`1 <= pPlan`), higher step correctness (`sLow < sHigh`) strictly elevates the joint Duet-PRM score (`pPlan * sLow < pPlan * sHigh`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Duet-PRM Factorized Plan-Reliability x Step-Correctness Monotonicity) (Python `0/0/0`, `eb3624f2a81aee13`):** exact-Q/integer verification.
