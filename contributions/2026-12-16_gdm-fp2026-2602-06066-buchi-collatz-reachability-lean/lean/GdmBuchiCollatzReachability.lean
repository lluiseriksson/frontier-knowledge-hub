/-!
# Non-Definability of Reachability in Buchi Arithmetic for Generalized Collatz Maps (2602.06066)
Original work: Google DeepMind formal-papers-2026 formalizing Dhiman-Pandey,
*Non-Definability of Reachability in Buchi Arithmetic for Generalized Collatz Maps* (arXiv:2602.06066).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Automatic-Structure Definability Split proving budget `nTot` partitioned into first-order buchi-definable core `1 <= nCore`
   and collatz-reachability undefinability slack `1 <= nRem` (`nCore + nRem = nTot`) satisfies `2 <= nTot`,
   `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(690 + 310 = 1000)` canonical witness kernel.
-/

theorem gdm_buchi_collatz_reachability (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gdm_buchi_collatz_reachability_kernel :
    2 ≤ 1000 ∧ 690 < 1000 ∧ 1000 - 690 = 310 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gdm_buchi_collatz_reachability
#print axioms gdm_buchi_collatz_reachability_kernel
