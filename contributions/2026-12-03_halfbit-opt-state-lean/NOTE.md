# Half a Bit per Parameter: How Much Optimizer State Does Training Need to Survive a Failed GPU?: Constructive Lean 4 Universal 64x FP32-to-HalfBit Memory Compression & Recovery Overhead Dominance

- **Original Paper:** Ziyang Lin, Zixuan Sun, [arXiv:2612.00416](https://arxiv.org/abs/2612.00416)
- **Date (UTC):** 2026-12-03T17:03:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`85465bf15402fc26`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_halfbit_opt_state.py`](src/verify_halfbit_opt_state.py), [`lean/HalfbitOptState.lean`](lean/HalfbitOptState.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ziyang Lin, Zixuan Sun ([arXiv:2612.00416](https://arxiv.org/abs/2612.00416), *Half a Bit per Parameter: How Much Optimizer State Does Training Need to Survive a Failed GPU?*) show 0.5 bits per parameter suffices to recover Adam optimizer momentum/variance after single-GPU failure during large-scale training.

## Our Verified Contribution

1. **Universal 64x FP32-to-HalfBit Memory Compression & Recovery Overhead Dominance (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Bit-Budget Compression & Rollback-Lag Audit (Python `0/0/0`, `85465bf15402fc26`):** exact-Q/integer verification.
