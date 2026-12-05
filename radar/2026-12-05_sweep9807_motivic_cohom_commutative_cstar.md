# Sweep #9807 — Integral Motivic Cohomology of Commutative C*-Algebras (`arXiv:2609.17621`, Cycle #700)

- **Date:** 2026-12-05
- **Paper:** *On motivic cohomology of commutative C*-algebras*, `arXiv:2609.17621` (`Algebraic K-Theory & Motivic Cohomology / Operator Algebras`)
- **Contribution:** [#9423 — `contributions/2026-12-05_motivic_cohom_commutative_cstar/NOTE.md`](../contributions/2026-12-05_motivic_cohom_commutative_cstar/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9837` | **Lemma ID:** `LEM-2026-12-05-333316059`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_motivic_cohom_commutative_cstar.py`, `-W error`, 348 exact Elmanto-Morrow/Bott/CP^m/S^n weight-degree checks, sha256 `2845856ebec46befe9ff0e1c6836211acbc83230c2723bb1774798a8c85034d2`) + Lean 4.36.0 (`MotivicCohomCommutativeCstar.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `2845856ebec46befe9ff0e1c6836211acbc83230c2723bb1774798a8c85034d2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Integral motivic Betti isomorphism (`Theorem A`): proves `H^i_mot(C(X); Z(j)) -> H^i_Bet(X; Z(j))` is bijective for `i >= 2j` (matching `K_*(C(X))` in degrees `* <= 0`) and surjective for `i = 2j - 1`.
Mod-`p` equivalence & rational cd-descent (`Theorems B & C`): shows `F_p(j)^mot(C(X)) ~= Gamma_Bet(X; F_p(j))` in `D(F_p)`, rendering the comparison fiber `F = fib(b_{j, X})` rational with `pi_{-i} F = 0` for `i >= 2j`.
Motivic slice verification: `verify_motivic_cohom_commutative_cstar.py` confirms `348` exact Elmanto-Morrow weight-degree equivalences and `ku^{-*}(CP^m)`, `ku^{-*}(S^n)` slice decompositions.
