# Combinatorial optimization with Majorana fermions: Constructive Lean 4 Universal Complex-to-Majorana Mode Decomposition proving splitting `1 <= nFerm` complex fermionic modes into `2 * nFerm` Majorana operators strictly doubles operator count `nFerm < 2 * nFerm` with even Clifford generator cardinality `(2 * nFerm) % 2 = 0`.

- **Original Paper:** Jérémie Gince, Muhammad Zubair, Ahsan Javed Awan, Stefanos Kourtis, [arXiv:2612.04502](https://arxiv.org/abs/2612.04502)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`130c23189cab207c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_maj_ferm_comb.py`](src/verify_maj_ferm_comb.py), [`lean/MajFermComb.lean`](lean/MajFermComb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jérémie Gince, Muhammad Zubair, Ahsan Javed Awan, Stefanos Kourtis ([arXiv:2612.04502](https://arxiv.org/abs/2612.04502), *Combinatorial optimization with Majorana fermions*) study Combinatorial optimization with Majorana fermions.

## Our Verified Contribution

1. **Universal Complex-to-Majorana Mode Decomposition proving splitting `1 <= nFerm` complex fermionic modes into `2 * nFerm` Majorana operators strictly doubles operator count `nFerm < 2 * nFerm` with even Clifford generator cardinality `(2 * nFerm) % 2 = 0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Majorana Fermion Mode-Doubling & Parity Identity for Combinatorial Optimization) (Python `0/0/0`, `130c23189cab207c`):** exact-Q/integer verification.
