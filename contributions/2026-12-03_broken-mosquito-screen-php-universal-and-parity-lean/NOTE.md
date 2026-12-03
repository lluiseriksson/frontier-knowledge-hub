# Fine Structure of the Field of Sets for the Broken Mosquito Screen Problem: Constructive Lean 4 Universal PHP_n^{n+1} Impossibility, Odd-Grid Parity Obstruction & Zero-Axiom [] 4x4 Imbalance Kernel

- **Original Paper:** Paul J. Voda, [arXiv:2612.04069](https://arxiv.org/abs/2612.04069)
- **Date (UTC):** 2026-12-03T08:16:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5091273fbd99577d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_broken_mosquito_screen_php.py`](src/verify_broken_mosquito_screen_php.py), [`lean/BrokenMosquitoScreenPHP.lean`](lean/BrokenMosquitoScreenPHP.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Paul J. Voda ([arXiv:2612.04069](https://arxiv.org/abs/2612.04069), *The Fine Structure of the Field of Sets for the Broken Mosquito Screen Problem*) adapts Haken-Cook bottleneck counting with set-theoretic fences for the Broken Mosquito Screen and Pigeonhole Principle proof-complexity problems.

## Our Verified Contribution

1. **Universal Constructive `PHP_n^{n+1}` Impossibility, Odd-Width `m^2 - 2` Parity Obstruction & Zero-Axiom `[]` 4x4 Checkerboard Imbalance Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal Pigeonhole Principle `PHP_n^{n+1}`: for EVERY `n : Nat`, no injective `f : Fin (n+1) -> Fin n` exists (constructive induction with `0 Classical.choice`!); (b) universal odd-width Broken Mosquito Screen obstruction: `(2k+1)^2 - 2` is ALWAYS odd (`!= 2*q`); and (c) **ZERO-AXIOM `[]`** exact verification of the 4x4 mutilated-screen parity imbalance (`6` even vs `8` odd squares -> `0` domino tilings!).
2. **Exhaustive `PHP_1^2..PHP_4^5` (1,114 Maps) & Exact 4x4 Domino-Tiling Backtracking Audit (Python `0/0/0`):** Exhaustively audits `PHP_1..PHP_4` (0 injections out of 1,114 maps) and confirms full 4x4 has 36 tilings vs 0 on opposite-corner broken 4x4.
