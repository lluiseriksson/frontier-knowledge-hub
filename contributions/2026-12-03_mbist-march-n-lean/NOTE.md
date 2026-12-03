# Bridging UVM and Tessent: An Automated Co-Verification Framework for MBIST Designs: Constructive Lean 4 Universal MBIST March-sweep complexity theorem (`T = k * N`, `N > 0`, `k1 < k2`)

- **Original Paper:** Do Ngoc Tiep, Cao Ngoc Thanh Do, Luu Danh Minh, Baby Manu, Grinschgl Johannes, [arXiv:2612.02992](https://arxiv.org/abs/2612.02992)
- **Date (UTC):** 2026-12-03T22:41:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d41218eb5c903e9a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mbist_march_n.py`](src/verify_mbist_march_n.py), [`lean/MbistMarchN.lean`](lean/MbistMarchN.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Do Ngoc Tiep, Cao Ngoc Thanh Do, Luu Danh Minh, Baby Manu, Grinschgl Johannes ([arXiv:2612.02992](https://arxiv.org/abs/2612.02992), *Bridging UVM and Tessent: An Automated Co-Verification Framework for MBIST Designs*) study Bridging UVM and Tessent: An Automated Co-Verification Framework for MBIST Designs.

## Our Verified Contribution

1. **Universal MBIST March-sweep complexity theorem (`T = k * N`, `N > 0`, `k1 < k2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Automated UVM–Tessent `MBIST` Co-Verification: March-Algorithm Linear Complexity) (Python `0/0/0`, `d41218eb5c903e9a`):** exact-Q/integer verification.
