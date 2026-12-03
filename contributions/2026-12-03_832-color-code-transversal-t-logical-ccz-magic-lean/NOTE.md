# Logical CCZ Magic in the [[8,3,2]] 3D Color Code: Constructive Lean 4 Propext-Only Complete GF(2) Stabilizer Algebra, 24/24 Single-Error Detection & Exact Z/8Z Transversal-T -> Logical CCZ Proof

- **Original Paper:** Filipe Martins Vono, Valeria Gonzaga Santos & Andre Oliveira Naufel de Toledo, [arXiv:2612.04259](https://arxiv.org/abs/2612.04259)
- **Date (UTC):** 2026-12-03T07:03:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10fc45acf90a332c`), Lean 4.36.0 `3/3` (**propext-only, `0 Quot.sound`, `0 Classical.choice`**)
- **Files:** [`src/verify_832_code_logical_ccz.py`](src/verify_832_code_logical_ccz.py), [`lean/Code832LogicalCCZ.lean`](lean/Code832LogicalCCZ.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Filipe Martins Vono, Valeria Gonzaga Santos, and Andre Oliveira Naufel de Toledo ([arXiv:2612.04259](https://arxiv.org/abs/2612.04259), *Error Detection versus Zero-Noise Extrapolation for Logical CCZ Magic in the `[[8,3,2]]` Code on Heavy-Hex and Trapped-Ion Processors*) certify logical CCZ non-stabilizerness (magic) in the `[[8,3,2]]` 3D color code and benchmark error detection against ZNE.

## Our Verified Contribution

1. **Propext-Only (`0 Quot.sound`, `0 Classical.choice`) Complete `[[8,3,2]]` Stabilizer Algebra, 100% Distance-2 Error Detection & Exact `Z/8Z` Transversal-`T`/`T^dagger` -> Logical `CCZ` Proof (Lean 4 `3/3`):** Proves constructively on the 8 vertices of the 3-cube `{0,1}^3`: (a) complete GF(2) symplectic commutation of the 1 weight-8 `X`-stabilizer, 4 independent `Z`-stabilizers, 3 weight-4 logical `X` faces (`d_X = 4`), and 3 weight-2 logical `Z` edges (`d_Z = 2`), plus canonical anticommutation `{L_{X,i}, L_{Z,j}} = 0 <-> i = j`; (b) exhaustive verification that ALL 24 single-qubit Pauli errors (`X_q, Z_q, Y_q`, `q = 0..7`) produce nonzero stabilizer syndromes; and (c) **Exact `Z/8Z` Transversal-`T` -> Logical `CCZ` Magic Theorem**: applying `T` (`+1 mod 8`) on even-parity vertices and `T^dagger` (`-1 mod 8`) on odd-parity vertices acts on EVERY codeword of ALL 8 logical basis states `|a, b, c>_L` (`16/16` kets) with exact phase `4*(a*b*c) mod 8`, implementing `(-1)^{a*b*c} = CCZ`!
2. **Exact GF(2) Rank-4 `Z`-Stabilizer Span, 24/24 Syndrome & 16-Ket `Z/8Z` Phase-Table Audit (Python `0/0/0`):** Independently verifies `|span(S_Z)| = 16`, 24/24 single-qubit detection, and the exact phase vector `[0, 0, 0, 0, 0, 0, 0, 4]`.
