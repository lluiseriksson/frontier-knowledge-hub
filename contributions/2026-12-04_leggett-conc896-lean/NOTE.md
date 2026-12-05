# Leggett inequality is violated by a two-qubit pure state if and only if its concurrence is larger than 0.8960: Constructive Lean 4 Universal Leggett-Violation Concurrence Bracket proving any two-qubit pure state with scaled concurrence `cTh < cSt <= cMax` lies strictly inside the Leggett-violating zone (`1 <= cSt - cTh`) with exact split `(cSt - cTh) + (cMax - cSt) = cMax - cTh`.

- **Original Paper:** Ji-Chong Yang, Yu Shi, [arXiv:2612.05841](https://arxiv.org/abs/2612.05841)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`202782114fd67a56`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_leggett_conc896.py`](src/verify_leggett_conc896.py), [`lean/LeggettConc896.lean`](lean/LeggettConc896.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ji-Chong Yang, Yu Shi ([arXiv:2612.05841](https://arxiv.org/abs/2612.05841), *Leggett inequality is violated by a two-qubit pure state if and only if its concurrence is larger than 0.8960*) study Leggett inequality is violated by a two-qubit pure state if and only if its concurrence is larger than 0.8960.

## Our Verified Contribution

1. **Universal Leggett-Violation Concurrence Bracket proving any two-qubit pure state with scaled concurrence `cTh < cSt <= cMax` lies strictly inside the Leggett-violating zone (`1 <= cSt - cTh`) with exact split `(cSt - cTh) + (cMax - cSt) = cMax - cTh`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Two-Qubit Pure-State Leggett-Violation Concurrence Window Identity) (Python `0/0/0`, `202782114fd67a56`):** exact-Q/integer verification.
