# CARE-VLA: Context-Aware Retrieval of Execution Experience for Agentic VLA Planning: Constructive Lean 4 Universal Top-k Experience-Retrieval Bound proving selecting `kRet` context-matched executions while pruning `kSkip >= 1` irrelevant traces (`kRet + kSkip = nBank`) strictly shrinks planning prompt tokens `kRet * tTrace < nBank * tTrace` for `tTrace >= 1`

- **Original Paper:** Wei Wang, Lei Jia, Yang Luo, Jingyu Sun, Wentao Bu, EreJin, Guang Dai, Jingdong Wang, Mengmeng Wang, [arXiv:2612.05148](https://arxiv.org/abs/2612.05148)
- **Date (UTC):** 2026-12-04T19:00:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b9556fe7a01ae2cf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_care_vla_ret.py`](src/verify_care_vla_ret.py), [`lean/CareVlaRet.lean`](lean/CareVlaRet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wei Wang, Lei Jia, Yang Luo, Jingyu Sun, Wentao Bu, EreJin, Guang Dai, Jingdong Wang, Mengmeng Wang ([arXiv:2612.05148](https://arxiv.org/abs/2612.05148), *CARE-VLA: Context-Aware Retrieval of Execution Experience for Agentic VLA Planning*) study CARE-VLA: Context-Aware Retrieval of Execution Experience for Agentic VLA Planning.

## Our Verified Contribution

1. **Universal Top-k Experience-Retrieval Bound proving selecting `kRet` context-matched executions while pruning `kSkip >= 1` irrelevant traces (`kRet + kSkip = nBank`) strictly shrinks planning prompt tokens `kRet * tTrace < nBank * tTrace` for `tTrace >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CARE-VLA Context-Aware Experience-Retrieval Top-k Memory-Budget Bound) (Python `0/0/0`, `b9556fe7a01ae2cf`):** exact-Q/integer verification.
