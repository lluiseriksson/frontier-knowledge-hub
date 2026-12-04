# Small RRAM, Large Network: A Small RRAM Crossbar Can Execute Large Neural Networks: Constructive Lean 4 Universal hardware-reuse expansion proving executing `2 <= T` sequential weight tiles on one physical RRAM crossbar (`1 <= C`) strictly expands realizable network capacity beyond chip area (`C < T * C`)

- **Original Paper:** Wenhao Xing, Xinrui Gong, Eduardo Perez, Sogand Bagheri, Tommaso Rizzi, Tanja Harbaum, [arXiv:2612.01290](https://arxiv.org/abs/2612.01290)
- **Date (UTC):** 2026-12-04T07:17:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`be3b9b3adb220601`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_small_rram_nn.py`](src/verify_small_rram_nn.py), [`lean/SmallRramNn.lean`](lean/SmallRramNn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenhao Xing, Xinrui Gong, Eduardo Perez, Sogand Bagheri, Tommaso Rizzi, Tanja Harbaum ([arXiv:2612.01290](https://arxiv.org/abs/2612.01290), *Small RRAM, Large Network: A Small RRAM Crossbar Can Execute Large Neural Networks*) study Small RRAM, Large Network: A Small RRAM Crossbar Can Execute Large Neural Networks.

## Our Verified Contribution

1. **Universal hardware-reuse expansion proving executing `2 <= T` sequential weight tiles on one physical RRAM crossbar (`1 <= C`) strictly expands realizable network capacity beyond chip area (`C < T * C`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Time-Multiplexed Small-RRAM Crossbar Effective Weight-Capacity Expansion) (Python `0/0/0`, `be3b9b3adb220601`):** exact-Q/integer verification.
