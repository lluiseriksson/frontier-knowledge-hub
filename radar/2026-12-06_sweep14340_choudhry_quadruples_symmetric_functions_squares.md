# Sweep #14340 — Choudhry (arXiv:2611.29568): Quadruples of Integers with Square Elementary Symmetric Functions (`arXiv:2611.29568`, Cycle #1228)

- **Date:** 2026-12-06
- **Paper:** *Quadruples of integers whose elementary symmetric functions are perfect squares*, `arXiv:2611.29568` (`math.NT`)
- **Contribution:** [#13397 — `contributions/2026-12-06_choudhry_quadruples_symmetric_functions_squares/NOTE.md`](../contributions/2026-12-06_choudhry_quadruples_symmetric_functions_squares/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-14370` | **Lemma ID:** `LEM-2026-12-06-333316587`
- **Verification:** **CLEAN PASS** — verify_choudhry_quadruples_symmetric_functions_squares.py PASS 547/547 + ChoudhryQuadruplesSymSquares.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `4f741e37364fe67610b74018322d8dfd6edebffdc1bf478c9ccf555d262fbad2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 547/547 exact checks including all 5 reduced quadruples in Table 1 and the 15-digit 2P quadruple.
Verified exact Fraction tangent doubling on Y^2 = X^3 - X^2 + 578767X - 173493663 and second generator (1909/4, 116261/8).
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems including param_s1_universal_square, param_s4_universal_fourth, and smallest_s1..s4_sq.
