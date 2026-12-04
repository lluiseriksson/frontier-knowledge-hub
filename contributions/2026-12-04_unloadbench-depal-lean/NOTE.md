# UnloadBench: A Closed-Loop, Ground-Truth-Free Benchmark for Robotic Truck Unloading and Depalletizing: Constructive Lean 4 Universal closed-loop inventory conservation proving unloaded plus remaining palletized boxes (`nUnl + nRem = nPal`) bounds completed picks (`nUnl <= nPal`) and uniquely fixes remaining cargo (`nRem = nPal - nUnl`)

- **Original Paper:** Haohua Que, Yishan Wang, Haojia Gao, Mingkai Liu, Qian Zhang, Aolin You, [arXiv:2612.02100](https://arxiv.org/abs/2612.02100)
- **Date (UTC):** 2026-12-04T09:44:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`65a072c4a2051b45`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_unloadbench_depal.py`](src/verify_unloadbench_depal.py), [`lean/UnloadbenchDepal.lean`](lean/UnloadbenchDepal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haohua Que, Yishan Wang, Haojia Gao, Mingkai Liu, Qian Zhang, Aolin You ([arXiv:2612.02100](https://arxiv.org/abs/2612.02100), *UnloadBench: A Closed-Loop, Ground-Truth-Free Benchmark for Robotic Truck Unloading and Depalletizing*) study UnloadBench: A Closed-Loop, Ground-Truth-Free Benchmark for Robotic Truck Unloading and Depalletizing.

## Our Verified Contribution

1. **Universal closed-loop inventory conservation proving unloaded plus remaining palletized boxes (`nUnl + nRem = nPal`) bounds completed picks (`nUnl <= nPal`) and uniquely fixes remaining cargo (`nRem = nPal - nUnl`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UnloadBench Robotic Depalletizing Box-Inventory Conservation Law) (Python `0/0/0`, `65a072c4a2051b45`):** exact-Q/integer verification.
