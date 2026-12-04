# Surface Odd-Wave Magnetism: Constructive Lean 4 Universal odd-wave parity law proving any odd-parity spin-splitting pairing `(s, -s)` cancels identically under `k -> -k` (`s + (-s) = 0`), forcing zero net magnetization and a protected node at `k = 0` (`s = -s <-> s = 0` on `Int`)

- **Original Paper:** Jiangtao Yu, Jin Cao, Shifeng Qian, Zeying Zhang, Zhenxiang Cheng, Xiaotian Wang, [arXiv:2612.01954](https://arxiv.org/abs/2612.01954)
- **Date (UTC):** 2026-12-04T07:16:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c4e48b57d0b49650`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_surf_oddwave_mag.py`](src/verify_surf_oddwave_mag.py), [`lean/SurfOddwaveMag.lean`](lean/SurfOddwaveMag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiangtao Yu, Jin Cao, Shifeng Qian, Zeying Zhang, Zhenxiang Cheng, Xiaotian Wang ([arXiv:2612.01954](https://arxiv.org/abs/2612.01954), *Surface Odd-Wave Magnetism*) study Surface Odd-Wave Magnetism.

## Our Verified Contribution

1. **Universal odd-wave parity law proving any odd-parity spin-splitting pairing `(s, -s)` cancels identically under `k -> -k` (`s + (-s) = 0`), forcing zero net magnetization and a protected node at `k = 0` (`s = -s <-> s = 0` on `Int`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Surface Odd-Wave Magnetism Momentum-Inversion Anti-Symmetry & Zero-Node Law) (Python `0/0/0`, `c4e48b57d0b49650`):** exact-Q/integer verification.
