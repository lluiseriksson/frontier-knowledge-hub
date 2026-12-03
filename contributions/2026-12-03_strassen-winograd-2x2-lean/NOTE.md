# Strassen-Winograd Matrix Multiplies and Apple Silicon: Two Fast Things That Go Fast Together: Constructive Lean 4 Universal Exact 2x2 Winograd 7-Multiplication Algebraic Identity & Inductive 7^k < 8^k Savings

- **Original Paper:** David G. Andersen, [arXiv:2612.03052](https://arxiv.org/abs/2612.03052)
- **Date (UTC):** 2026-12-03T17:03:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d719861544c4cdfb`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_strassen_winograd_2x2.py`](src/verify_strassen_winograd_2x2.py), [`lean/StrassenWinograd2x2.lean`](lean/StrassenWinograd2x2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

David G. Andersen ([arXiv:2612.03052](https://arxiv.org/abs/2612.03052), *Strassen-Winograd Matrix Multiplies and Apple Silicon: Two Fast Things That Go Fast Together*) demonstrate Strassen-Winograd fast matrix multiplication accelerates LLM prefill on unified-memory Apple Silicon M1-M4 systems.

## Our Verified Contribution

1. **Universal Exact 2x2 Winograd 7-Multiplication Algebraic Identity & Inductive 7^k < 8^k Savings (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer 7-Mul Winograd Identity & Recursive Savings Audit (Python `0/0/0`, `d719861544c4cdfb`):** exact-Q/integer verification.
