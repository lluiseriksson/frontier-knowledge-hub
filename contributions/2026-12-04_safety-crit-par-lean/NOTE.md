# Safety-Critical Parameters in LLMs and MLLMs: Identification, Characterization, and Intervention: Constructive Lean 4 Universal Targeted-Intervention Locality proving intervening solely on a sparse safety-critical subset `kCrit < nTot` leaves strictly positive bulk capability weights `1 <= nTot - kCrit` untouched with exact conservation `kCrit + (nTot - kCrit) = nTot`

- **Original Paper:** Zefeng Wu, Weiwei Qi, Wei Gu, Tianhang Zheng, Zikang Zhang, Xiaojun Jia, Zhan Qin, Kui Ren, [arXiv:2612.05693](https://arxiv.org/abs/2612.05693)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1db782ec58550478`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_safety_crit_par.py`](src/verify_safety_crit_par.py), [`lean/SafetyCritPar.lean`](lean/SafetyCritPar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zefeng Wu, Weiwei Qi, Wei Gu, Tianhang Zheng, Zikang Zhang, Xiaojun Jia, Zhan Qin, Kui Ren ([arXiv:2612.05693](https://arxiv.org/abs/2612.05693), *Safety-Critical Parameters in LLMs and MLLMs: Identification, Characterization, and Intervention*) study Safety-Critical Parameters in LLMs and MLLMs: Identification, Characterization, and Intervention.

## Our Verified Contribution

1. **Universal Targeted-Intervention Locality proving intervening solely on a sparse safety-critical subset `kCrit < nTot` leaves strictly positive bulk capability weights `1 <= nTot - kCrit` untouched with exact conservation `kCrit + (nTot - kCrit) = nTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Safety-Critical LLM/MLLM Parameter-Subset Locality Conservation) (Python `0/0/0`, `1db782ec58550478`):** exact-Q/integer verification.
