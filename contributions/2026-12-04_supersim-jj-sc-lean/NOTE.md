# SuperSIM+: Benchmarking Stochastic-Computing Neural Networks Based on Superconducting Josephson Devices: Constructive Lean 4 Universal Unipolar Stochastic-AND Probability Closure proving that for independent bitstream ones-counts `a <= L` and `b <= L`, their unipolar AND product stays in `[0, 1]` (`a * b <= L * L`) and is bounded by both inputs (`a * b <= a * L ∧ a * b <= L * b`)

- **Original Paper:** Yunpeng Yao, Wenhui Luo, Yirong Kan, Nobuyuki Yoshikawa, Naoki Takeuchi, Olivia Chen, [arXiv:2612.04988](https://arxiv.org/abs/2612.04988)
- **Date (UTC):** 2026-12-04T18:59:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3f802d07dde429cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_supersim_jj_sc.py`](src/verify_supersim_jj_sc.py), [`lean/SupersimJjSc.lean`](lean/SupersimJjSc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yunpeng Yao, Wenhui Luo, Yirong Kan, Nobuyuki Yoshikawa, Naoki Takeuchi, Olivia Chen ([arXiv:2612.04988](https://arxiv.org/abs/2612.04988), *SuperSIM+: Benchmarking Stochastic-Computing Neural Networks Based on Superconducting Josephson Devices*) study SuperSIM+: Benchmarking Stochastic-Computing Neural Networks Based on Superconducting Josephson Devices.

## Our Verified Contribution

1. **Universal Unipolar Stochastic-AND Probability Closure proving that for independent bitstream ones-counts `a <= L` and `b <= L`, their unipolar AND product stays in `[0, 1]` (`a * b <= L * L`) and is bounded by both inputs (`a * b <= a * L ∧ a * b <= L * b`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SuperSIM+ Josephson Stochastic-Computing Unipolar Bitstream Product Bound) (Python `0/0/0`, `3f802d07dde429cd`):** exact-Q/integer verification.
