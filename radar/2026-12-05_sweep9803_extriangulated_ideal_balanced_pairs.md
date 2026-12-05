# Sweep #9803 — Ideal Balanced Pairs & Cotorsion Triples in n-Exangulated Categories (`arXiv:2610.28657`, Cycle #696)

- **Date:** 2026-12-05
- **Paper:** *Ideal balanced pairs in n-exangulated categories*, `arXiv:2610.28657` (`Homological Algebra & Category Theory / n-Exangulated Categories`)
- **Contribution:** [#9419 — `contributions/2026-12-05_extriangulated_ideal_balanced_pairs/NOTE.md`](../contributions/2026-12-05_extriangulated_ideal_balanced_pairs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9833` | **Lemma ID:** `LEM-2026-12-05-333316055`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_extriangulated_ideal_balanced_pairs.py`, `-W error`, 165 exact Galois-closure/pullback/n-exangle checks, sha256 `5b22986274d843aa0b3b54b0cf809211f8f4fe9319b01a506908d58a3229601c`) + Lean 4.36.0 (`ExtriangulatedIdealBalancedPairs.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `5b22986274d843aa0b3b54b0cf809211f8f4fe9319b01a506908d58a3229601c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Cotorsion triples induce ideal balanced pairs (`Thms Th0 & Th2`): constructs ideal balanced pairs `(I, J)` from resolving-coresolving object-ideal cotorsion triples `(I, K, J)`, with converse equivalence under extension-closure and compatibility.
Additive subfunctor duality (`Prop BP1`, `Thm Th1`, `Sec 4`): proves `(I, J)` is an ideal balanced pair iff `E_I = E^J` iff `F = E_I = E^J` is an additive subfunctor with enough projective/injective morphisms and `I = F-proj`, `J = F-inj`.
Finite Ext-pairing Galois verification: `verify_extriangulated_ideal_balanced_pairs.py` checks `165` exact pullback/pushout closures and Galois closure uniqueness laws.
