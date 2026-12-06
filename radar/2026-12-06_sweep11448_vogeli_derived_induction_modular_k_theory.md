# Sweep #11448 — Derived Induction Theory for p-Adic Algebraic K-Groups of Modular Group Algebras (`arXiv:2510.25763`, Cycle #1006)

- **Date:** 2026-12-06
- **Paper:** *Derived induction theory for the K-theory of modular group algebras*, `arXiv:2510.25763` (`Modular Representation Theory, Equivariant K-Theory & Spectral Green Functors`)
- **Contribution:** [#10786 — `contributions/2026-12-06_vogeli_derived_induction_modular_k_theory/NOTE.md`](../contributions/2026-12-06_vogeli_derived_induction_modular_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11478` | **Lemma ID:** `LEM-2026-12-06-333316365`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_vogeli_derived_induction_modular_k_theory.py`, `-W error`, 32 checks) + Lean 4.36.0 (`VogeliDerivedInductionModularKTheory.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `123d2d621cbeeaa073f690cf6256ecd853e5623859658fd8e3a099db5bbeeecb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Singular K-Theory Spectral Green Functor (Theorems B-C): promotes K(stmod(kH)) to a spectral Green functor satisfying p-subgroup induction when G is p-isolated.
- Explicit p-Adic K-Group Computations (Theorems A & D): reduces K_n(kG; Z_p) to Weyl coinvariants on TI Sylow subgroups and computes K_{2i-1}(kG; Z_p) ~ k^{(p-1)/|W| i} when |S|=p.
