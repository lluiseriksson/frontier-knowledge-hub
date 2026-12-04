# FINEST: A Benchmark for Submillimeter Robotic Insertion with Exploratory Demonstrations and Force Feedback: Constructive Lean 4 Universal Submillimeter Clearance Feasibility proving that when peg diameter `dPeg` plus diametral clearance `clr` equals hole diameter `dHole` and force-guided lateral error satisfies `eLat <= clr`, insertion remains collision-free `dPeg + eLat <= dHole`

- **Original Paper:** Pengwei Zhang, Weigang Xue, Shangxuan Zhang, Kailin Lyu, Mengyang Li, Yongwei Zhang, Yongen Zhao, Yiman Li, Jiazhe Wei, Xinpan Meng, Zhenghua Ma, Fang Deng, Hao Sun, Ce Hao, Long Cheng, [arXiv:2612.04960](https://arxiv.org/abs/2612.04960)
- **Date (UTC):** 2026-12-04T18:59:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`068840d15b96c4f1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_finest_submm_ins.py`](src/verify_finest_submm_ins.py), [`lean/FinestSubmmIns.lean`](lean/FinestSubmmIns.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pengwei Zhang, Weigang Xue, Shangxuan Zhang, Kailin Lyu, Mengyang Li, Yongwei Zhang, Yongen Zhao, Yiman Li, Jiazhe Wei, Xinpan Meng, Zhenghua Ma, Fang Deng, Hao Sun, Ce Hao, Long Cheng ([arXiv:2612.04960](https://arxiv.org/abs/2612.04960), *FINEST: A Benchmark for Submillimeter Robotic Insertion with Exploratory Demonstrations and Force Feedback*) study FINEST: A Benchmark for Submillimeter Robotic Insertion with Exploratory Demonstrations and Force Feedback.

## Our Verified Contribution

1. **Universal Submillimeter Clearance Feasibility proving that when peg diameter `dPeg` plus diametral clearance `clr` equals hole diameter `dHole` and force-guided lateral error satisfies `eLat <= clr`, insertion remains collision-free `dPeg + eLat <= dHole` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FINEST Submillimeter Robotic Insertion Peg-Hole Clearance Feasibility Bound) (Python `0/0/0`, `068840d15b96c4f1`):** exact-Q/integer verification.
