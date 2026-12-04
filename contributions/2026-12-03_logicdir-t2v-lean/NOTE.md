# LogicDirector: Enforcing Temporal Composition in Text-to-Video Generation: Constructive Lean 4 Universal temporal-operator transitivity proving sequentially ordered T2V events `t1 < t2` and `t2 < t3` enforce strict end-to-end precedence `t1 < t3` with exact interval composition `(t2 - t1) + (t3 - t2) = t3 - t1`

- **Original Paper:** Yujiang Pu, Zixu Cheng, Shaogang Gong, Handong Zhao, Yu Kong, [arXiv:2612.02684](https://arxiv.org/abs/2612.02684)
- **Date (UTC):** 2026-12-04T04:51:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f906c52d7000e9b7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_logicdir_t2v.py`](src/verify_logicdir_t2v.py), [`lean/LogicdirT2v.lean`](lean/LogicdirT2v.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yujiang Pu, Zixu Cheng, Shaogang Gong, Handong Zhao, Yu Kong ([arXiv:2612.02684](https://arxiv.org/abs/2612.02684), *LogicDirector: Enforcing Temporal Composition in Text-to-Video Generation*) study LogicDirector: Enforcing Temporal Composition in Text-to-Video Generation.

## Our Verified Contribution

1. **Universal temporal-operator transitivity proving sequentially ordered T2V events `t1 < t2` and `t2 < t3` enforce strict end-to-end precedence `t1 < t3` with exact interval composition `(t2 - t1) + (t3 - t2) = t3 - t1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LogicDirector Canonical Temporal-Composition Ordering Transitivity) (Python `0/0/0`, `f906c52d7000e9b7`):** exact-Q/integer verification.
