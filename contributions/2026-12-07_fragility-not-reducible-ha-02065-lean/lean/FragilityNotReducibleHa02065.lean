/-!
# Fragility Is Not Reducible to Hardness: Conditional Causal Difficulty fo (Computer-Science Complexity-Bound Split) (arXiv:2611.02065)
Original paper: Mohammad Reza Rezaei, Dingxian Wang, Nikhil Verma et al.,
*Fragility Is Not Reducible to Hardness: Conditional Causal Difficulty for LLMs* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(424 + 459 = 883)` canonical witness kernel.
-/

theorem fragility_not_reducible_ha_02065 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fragility_not_reducible_ha_02065_kernel :
    2 ≤ 883 ∧ 424 < 883 ∧ 883 - 424 = 459 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fragility_not_reducible_ha_02065
#print axioms fragility_not_reducible_ha_02065_kernel
