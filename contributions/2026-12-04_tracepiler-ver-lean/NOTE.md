# Tracepiler: Reasoning Traces as Programs: A Language and Checked Verdicts for Natural-Language Reasoning: Constructive Lean 4 Universal Checked-Verdict Soundness Conservation proving compiled traces partitioned into verified (`ver`), refuted (`ref`), and abstained (`abst`) summing to `tot` satisfy `ver + abst = tot` if and only if `ref = 0`

- **Original Paper:** Yeqi Gao, Xujie Si, [arXiv:2612.05963](https://arxiv.org/abs/2612.05963)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`030388a627289f56`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tracepiler_ver.py`](src/verify_tracepiler_ver.py), [`lean/TracepilerVer.lean`](lean/TracepilerVer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yeqi Gao, Xujie Si ([arXiv:2612.05963](https://arxiv.org/abs/2612.05963), *Tracepiler: Reasoning Traces as Programs: A Language and Checked Verdicts for Natural-Language Reasoning*) study Tracepiler: Reasoning Traces as Programs: A Language and Checked Verdicts for Natural-Language Reasoning.

## Our Verified Contribution

1. **Universal Checked-Verdict Soundness Conservation proving compiled traces partitioned into verified (`ver`), refuted (`ref`), and abstained (`abst`) summing to `tot` satisfy `ver + abst = tot` if and only if `ref = 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Tracepiler Checked-Verdict Reasoning-Trace Tri-Partition Conservation) (Python `0/0/0`, `030388a627289f56`):** exact-Q/integer verification.
