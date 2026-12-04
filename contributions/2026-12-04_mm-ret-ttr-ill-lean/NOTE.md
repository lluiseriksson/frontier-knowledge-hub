# The Illusion of Test-Time Reasoning in Multimodal Retrieval: Constructive Lean 4 Universal Test-Time Compute Overhead Bound proving positive chain-of-thought reasoning tokens `cCot >= 1` added to direct retrieval `cDir + cCot = cTtr` strictly inflate cost `cDir < cTtr`

- **Original Paper:** Jianrui Zhang, Anirudh Sundara Rajan, Brandon Han, Soochahn Lee, Sukanta Ganguly, Yong Jae Lee, [arXiv:2612.04601](https://arxiv.org/abs/2612.04601)
- **Date (UTC):** 2026-12-04T18:58:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7fb48ad5c112716b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mm_ret_ttr_ill.py`](src/verify_mm_ret_ttr_ill.py), [`lean/MmRetTtrIll.lean`](lean/MmRetTtrIll.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianrui Zhang, Anirudh Sundara Rajan, Brandon Han, Soochahn Lee, Sukanta Ganguly, Yong Jae Lee ([arXiv:2612.04601](https://arxiv.org/abs/2612.04601), *The Illusion of Test-Time Reasoning in Multimodal Retrieval*) study The Illusion of Test-Time Reasoning in Multimodal Retrieval.

## Our Verified Contribution

1. **Universal Test-Time Compute Overhead Bound proving positive chain-of-thought reasoning tokens `cCot >= 1` added to direct retrieval `cDir + cCot = cTtr` strictly inflate cost `cDir < cTtr` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multimodal Retrieval Test-Time Reasoning Token-Overhead Bound) (Python `0/0/0`, `7fb48ad5c112716b`):** exact-Q/integer verification.
