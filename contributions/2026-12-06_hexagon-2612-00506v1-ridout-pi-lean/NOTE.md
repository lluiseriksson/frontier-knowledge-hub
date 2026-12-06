# Ridout's Theorem for Pi (hexagon:2612.00506v1, Yin-Kai Yu): Constructive Lean 4.36.0 Subword Complexity Bound

- **Original Source:** Yin-Kai Yu, [hexagon:2612.00506v1](https://hexagonmath.org/2612.00506v1)
- **Date (UTC):** 2026-12-06T07:06:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1b7366ead7b374d4`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hexagon_ridout_pi.py`](src/verify_hexagon_ridout_pi.py), [`lean/HexagonRidoutPi.lean`](lean/HexagonRidoutPi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Yin-Kai Yu ([hexagon:2612.00506v1](https://hexagonmath.org/2612.00506v1), *Ridout's theorem for pi*) proves Ridout's finite-prime p-adic approximation inequality for pi and subword complexity limsup p_b(k)/k >= 2.

## Our Verified Contribution

1. **Universal Ridout Subword-Complexity Lower Bound (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Diophantine Slope & 15-Block Bound Audit (Python `0/0/0`, `1b7366ead7b374d4`):** exact-Q/integer verification.
