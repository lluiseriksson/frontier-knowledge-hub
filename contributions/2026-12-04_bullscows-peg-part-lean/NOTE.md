# Multilingual Bulls & Cows: Large Language Models Play Worse Than a Simple Algorithmic Policy: Constructive Lean 4 Universal Bulls-and-Cows clue invariant proving exact matches `b` (bulls) and misplaced matches `c` (cows) in a length-`L` code (`b + c <= L`) uniquely determine missed digits `L - (b + c)` with `(b + c) + (L - (b + c)) = L`

- **Original Paper:** Dmitrii Khizbullin, David R. Pugh, [arXiv:2612.01210](https://arxiv.org/abs/2612.01210)
- **Date (UTC):** 2026-12-04T09:45:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5db5b408452a15bf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bullscows_peg_part.py`](src/verify_bullscows_peg_part.py), [`lean/BullscowsPegPart.lean`](lean/BullscowsPegPart.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dmitrii Khizbullin, David R. Pugh ([arXiv:2612.01210](https://arxiv.org/abs/2612.01210), *Multilingual Bulls & Cows: Large Language Models Play Worse Than a Simple Algorithmic Policy*) study Multilingual Bulls & Cows: Large Language Models Play Worse Than a Simple Algorithmic Policy.

## Our Verified Contribution

1. **Universal Bulls-and-Cows clue invariant proving exact matches `b` (bulls) and misplaced matches `c` (cows) in a length-`L` code (`b + c <= L`) uniquely determine missed digits `L - (b + c)` with `(b + c) + (L - (b + c)) = L` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multilingual Bulls-and-Cows Feedback Peg-Conservation Bound) (Python `0/0/0`, `5db5b408452a15bf`):** exact-Q/integer verification.
