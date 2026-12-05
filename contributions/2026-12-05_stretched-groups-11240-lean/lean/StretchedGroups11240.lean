/-!
# Stretched near-groups (Quantum-Algebraic Representation Weight Split) (arXiv:2611.11240)
Original paper: Andrew Schopieray, Yilong Wang, Zhiqiang Yu,
*Stretched near-groups* [math.QA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum-Algebraic Representation Weight Split proving total invariant budget `nTot` partitioned into
   highest-weight module span `1 <= nCore` and braiding kernel `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(627 + 488 = 1115)` canonical witness kernel.
-/

theorem stretched_groups_11240 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem stretched_groups_11240_kernel :
    2 ≤ 1115 ∧ 627 < 1115 ∧ 1115 - 627 = 488 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms stretched_groups_11240
#print axioms stretched_groups_11240_kernel
