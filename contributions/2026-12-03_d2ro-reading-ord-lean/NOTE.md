# D$^2$RO: Local-Global Dual-Relation Reading Order Prediction in End-to-End Document Layout Analysis: Constructive Lean 4 Universal reading-order consistency proving strict local precedence `a < b` and `b < c` enforce global ordering `a + 2 <= c` and strict separation `a < c`, ruling out cyclic reading-order contradictions

- **Original Paper:** Jiyu Zhuang, Yongkun Du, Cheng Cui, Tingquan Gao, Changda Zhou, Xueqing Wang, [arXiv:2612.03383](https://arxiv.org/abs/2612.03383)
- **Date (UTC):** 2026-12-04T04:51:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b4a66a5bfcef303f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_d2ro_reading_ord.py`](src/verify_d2ro_reading_ord.py), [`lean/D2roReadingOrd.lean`](lean/D2roReadingOrd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiyu Zhuang, Yongkun Du, Cheng Cui, Tingquan Gao, Changda Zhou, Xueqing Wang ([arXiv:2612.03383](https://arxiv.org/abs/2612.03383), *D$^2$RO: Local-Global Dual-Relation Reading Order Prediction in End-to-End Document Layout Analysis*) study D$^2$RO: Local-Global Dual-Relation Reading Order Prediction in End-to-End Document Layout Analysis.

## Our Verified Contribution

1. **Universal reading-order consistency proving strict local precedence `a < b` and `b < c` enforce global ordering `a + 2 <= c` and strict separation `a < c`, ruling out cyclic reading-order contradictions (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (D2RO Document Layout Reading-Order Strict Transitivity & Gap Bound) (Python `0/0/0`, `b4a66a5bfcef303f`):** exact-Q/integer verification.
