# Sweep #10907 — Surface with Representable CH_0 yet No Universal 0-Cycle & Failure of Degree-4 Integral Hodge Modulo Torsion (`arXiv:2602.13435`, Cycle #910)

- **Date:** 2026-12-06
- **Paper:** *A surface with representable CH_0-group but no universal zero-cycle*, `arXiv:2602.13435` (`Algebraic Cycles, Bielliptic Surfaces & Integral Hodge Conjecture`)
- **Contribution:** [#10358 — `contributions/2026-12-06_alexandrou_bielliptic_no_universal_zero_cycle/NOTE.md`](../contributions/2026-12-06_alexandrou_bielliptic_no_universal_zero_cycle/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10937` | **Lemma ID:** `LEM-2026-12-06-333316269`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_alexandrou_bielliptic_no_universal_zero_cycle.py`, `-W error`, 129 exact Gauss reduced-form class-number-1 Heegner non-2-splitting and chain checks, sha256 `dec0d06929bc3c0bf2d29d3eb4a0e73bc213e24f98682030e11cfe12394cbad3`) + Lean 4.36.0 (`AlexandrouBiellipticNoUniversalZeroCycle.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `dec0d06929bc3c0bf2d29d3eb4a0e73bc213e24f98682030e11cfe12394cbad3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Surface counterexample to Colliot-Thelene / Totaro (Theorems thm:main_result, thm:intro_degeneration_S): constructs type-2 bielliptic S with representable CH_0 but no universal 0-cycle via nodal-chain Albanese obstruction.
- Integral Hodge counterexample modulo torsion (Corollary cor:integral_Hodge_S): constructs an explicit non-algebraic class delta_S in H^4(E x S, Z)/tor.
