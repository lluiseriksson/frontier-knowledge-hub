# Sweep #10368 — Direct Plus-Construction Proof that Tensor Product K-Theory Is Rational K(R)_Q (`arXiv:2606.11412`, Cycle #816)

- **Date:** 2026-12-05
- **Paper:** *Tensor Product K-theory is Rational Algebraic K-theory*, `arXiv:2606.11412` (`Multiplicative K-Theory, Free_x(R) Group Completion & Azumaya Deloopings`)
- **Contribution:** [#9906 — `contributions/2026-12-05_dubey_ji_tensor_product_k_theory/NOTE.md`](../contributions/2026-12-05_dubey_ji_tensor_product_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10398` | **Lemma ID:** `LEM-2026-12-05-333316175`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_dubey_ji_tensor_product_k_theory.py`, `-W error`, 150 exact tensor-det/GLn-stabilization/S-localization checks, sha256 `0206bbfa66e91487f23ddc1f6d16a22e25de52cd9307ffb14f9d5ab69a7cab6f`) + Lean 4.36.0 (`DubeyJiTensorKTheory.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `0206bbfa66e91487f23ddc1f6d16a22e25de52cd9307ffb14f9d5ab69a7cab6f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Direct plus-construction rationalization (Theorem A): proves tau_{>0} K(Free_tensor(R)) ~= tau_{>0} K(R)_Q cleanly without E_infinity ring spaces or homological stability.
- Generalization of Bass K_1: lifts K_1(Free_tensor(R)) = K_1(R) tensor Q uniformly to all higher degrees K_i (i > 0).
- S-localizations & Azumaya K-theory: recovers tau_{>0} K(R)[S^{-1}] from Free_tensor^S(R), directly impacting K(Az(R)) and quantum cellular automata.
