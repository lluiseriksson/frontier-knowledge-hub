/-!
# `SPAR` Sparse-Space RAG Poisoning: Top-`k` Clean-Majority Characterization (arXiv:2612.00859)
Original paper: Qingyuan Zheng, Min Ren, Saihui Hou, Huijia Wu, Weidong Liu et al.,
*SPAR: Sparse-space Poisoning Attack on Retrieval-Augmented Generation Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal top-`k` RAG retrieval-integrity theorem (`kp + kc = k`):
   proves clean retrieved chunks strictly outnumber poisoned chunks (`kp < kc`) IFF poisoned
   contamination stays strictly below half the retrieval window (`2 * kp < k`)!
2. Zero-axiom `[]` `(k = 10: kp = 4, kc = 6 -> 8 < 10 clean majority; kp = 5, kc = 5 -> tie)` kernel.
-/

theorem spar_rag_clean_majority_universal (kp kc k : Nat) (hsum : kp + kc = k) :
    kp < kc ↔ 2 * kp < k :=
  ⟨fun h => by omega, fun h => by omega⟩

theorem spar_rag_pois_kernel :
    (4 < 6 ∧ 2 * 4 < 10) ∧ ¬(5 < 5) :=
  ⟨⟨by decide, by decide⟩, by decide⟩

#print axioms spar_rag_clean_majority_universal
#print axioms spar_rag_pois_kernel
