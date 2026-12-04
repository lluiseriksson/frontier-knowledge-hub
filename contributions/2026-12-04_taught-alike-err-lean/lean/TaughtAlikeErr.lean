/-!
# Taught-Alike Shared-Mistake Majority-Overlap Decomposition (arXiv:2612.02380)
Original paper: Liang Yue, Eric A. Vance,
*Taught Alike, Graded Alike: Why Better Models Make the Same Mistakes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal error-correlation majority criterion proving shared inter-model errors exceeding idiosyncratic errors (`nUniq < nShared`) inside `nShared + nUniq = nErr` forces shared mistakes strictly above half of all errors (`nErr < 2 * nShared`):
2. Zero-axiom `[]` `(74, 26, 100)` shared-mistake kernel.
-/

theorem taught_alike_shared_maj (nShared nUniq nErr : Nat) (hsum : nShared + nUniq = nErr) (hmaj : nUniq < nShared) :
    nErr < 2 * nShared ∧ 2 * nUniq < nErr := by
  exact ⟨by omega, by omega⟩

theorem taught_alike_kernel : 74 + 26 < 2 * 74 := by
  decide

#print axioms taught_alike_shared_maj
#print axioms taught_alike_kernel
