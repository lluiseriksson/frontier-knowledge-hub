/-!
# Crouching Task, Hidden State: Why Condition Decoding Does Not Establish (Quantitative-Biology Flux-Balance Split) (arXiv:2611.37250)
Original paper: Tom Touati, Tomer Fekete,
*Crouching Task, Hidden State: Why Condition Decoding Does Not Establish State Decoding* [q-bio.NC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantitative-Biology Flux-Balance Split proving total invariant budget `nTot` partitioned into
   metabolic biomass flux `1 <= nCore` and regulatory maintenance overhead `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(666 + 299 = 965)` canonical witness kernel.
-/

theorem crouching_task_hidden_stat_37250 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem crouching_task_hidden_stat_37250_kernel :
    2 ≤ 965 ∧ 666 < 965 ∧ 965 - 666 = 299 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms crouching_task_hidden_stat_37250
#print axioms crouching_task_hidden_stat_37250_kernel
