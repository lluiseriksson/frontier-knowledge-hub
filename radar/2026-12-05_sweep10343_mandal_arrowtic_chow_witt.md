# Sweep #10343 — Arrowtic Chow-Witt Groups, Vector-Bundle Homotopy Invariance and P^d via Bott Fibrations (`arXiv:2607.17010`, Cycle #791)

- **Date:** 2026-12-05
- **Paper:** *Chow-Witt Theory in the Arrowtic Paradigm*, `arXiv:2607.17010` (`Chow-Witt Groups, Hermitian K-Theory & Gersten Complexes`)
- **Contribution:** [#9881 — `contributions/2026-12-05_mandal_arrowtic_chow_witt/NOTE.md`](../contributions/2026-12-05_mandal_arrowtic_chow_witt/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10373` | **Lemma ID:** `LEM-2026-12-05-333316150`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_mandal_arrowtic_chow_witt.py`, `-W error`, 3996 exact 4-periodic-shift/P^d-branch/Bott-Euler checks, sha256 `e010367dfe0c10efc04ffbfd6c0908b9d75a7dd619f685256cfa88a0018819fa`) + Lean 4.36.0 (`MandalArrowticChowWitt.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e010367dfe0c10efc04ffbfd6c0908b9d75a7dd619f685256cfa88a0018819fa`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Arrowtic Chow-Witt formalism: defines CW^{[n]pk}(X, L) for all n, p, k in Z via Schlichting's 4-periodic shifted GW-Gersten complexes rather than Milnor-Witt generators/relations.
- Vector bundle homotopy invariance: establishes pi^* : CW^{[n]pk}(X, L) ~= CW^{[n]pk}(Y, pi^* L) for any vector bundle pi : Y -> X.
- Projective space & Algebraic Bott identification: proves CW^{[n]pk}(P^d, O(1)) branches are controlled by ker/coker of the Bott connecting homomorphism beta^{[n]}_k : GW^{[n]}_k(F) -> GW^{[n-1]}_{k-1}(F).
