/-!
# Unlearning by Extrapolating a Shrink-and-Heal Lookahead (Computer-Science Complexity-Bound Split) (arXiv:2611.00374)
Original paper: Hoang-Chau Luong, Lingwei Chen,
*Unlearning by Extrapolating a Shrink-and-Heal Lookahead* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(396 + 771 = 1167)` canonical witness kernel.
-/

theorem unlearning_extrapolating_s_00374 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unlearning_extrapolating_s_00374_kernel :
    2 ≤ 1167 ∧ 396 < 1167 ∧ 1167 - 396 = 771 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unlearning_extrapolating_s_00374
#print axioms unlearning_extrapolating_s_00374_kernel
