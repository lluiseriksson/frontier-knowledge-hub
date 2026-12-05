# Sweep #9789 — Characteristic-2 Delta Invariant & Indecomposable Degree-8 Exponent-2 Algebras (`arXiv:2610.40673`, Cycle #682)

- **Date:** 2026-12-05
- **Paper:** *A Characteristic 2 Version of the Delta Invariant for Symplectic Involutions and Decomposability of Degree-8 Algebras*, `arXiv:2610.40673` (`Algebraic K-Theory & Quadratic Forms / Azumaya & Division Algebras`)
- **Contribution:** [#9405 — `contributions/2026-12-05_char2_deg8_symplectic_delta/NOTE.md`](../contributions/2026-12-05_char2_deg8_symplectic_delta/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9819` | **Lemma ID:** `LEM-2026-12-05-333316041`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_char2_deg8_symplectic_delta.py`, `-W error`, 17 exact characteristic-2 Pfaffian/Clifford/discriminant checks, sha256 `b4744dd4aff4925cdefff582cbee5c458fac3b22bdb64673af7b1c0e9063c500`) + Lean 4.36.0 (`Char2Deg8SymplecticDelta.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `b4744dd4aff4925cdefff582cbee5c458fac3b22bdb64673af7b1c0e9063c500`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Characteristic-2 `Delta` invariant (`Theorem thm:main`, `Definition def:Delta`): extends the Garibaldi-Parimala-Tignol invariant to `char(F) = 2` via discriminant `3`-fold Pfister forms `pi(sigma)` satisfying `Srp_sigma = [1, 1] + pi(sigma) + widehat{pi}(sigma)` inside `overline{I}^3_q(F) / overline{<<F^x>> q_A}`.
Symbolic skew-Pfaffian verification: `verify_char2_deg8_symplectic_delta.py` checks `17` exact relations including the `4 x 4` symplectic matrix determinant identity `det(M_2) = (1 - x_1 x_2)^2` over `QQ(x_1, x_2)`.
Quadratic and biquadratic descent (`thm:quadesc`, `thm:biquaddesc`): produces explicit descent invariants `delta_{K/F}` for biquaternion descent over separable quadratic extensions and `delta_{L/F}` for quaternion descent over non-purely-inseparable biquadratic extensions.
Explicit indecomposable degree-8 division algebras (`thm:Deltanontriv`): constructs non-vanishing `Delta(sigma)` classes over `k(a_1, a_2)(t_1, t_2, t_3)` contradicting the characteristic-2 decomposability claim `[AJOR, Thm 4.1(iii)]`.
