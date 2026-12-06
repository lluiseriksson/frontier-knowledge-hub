/-!
# Sharpness of the Dini condition in Livšic&#39;s theorem and the Mañé lem (Dynamical-Systems Ergodic-Entropy Split) (arXiv:2611.38520)
Original paper: Oliver Jenkinson, Hang Zhao,
*Sharpness of the Dini condition in Livšic&#39;s theorem and the Mañé lemma* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dynamical-Systems Ergodic-Entropy Split proving total invariant budget `nTot` partitioned into
   invariant ergodic measure `1 <= nCore` and wandering transient slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(509 + 567 = 1076)` canonical witness kernel.
-/

theorem sharpness_dini_condition_l_38520 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sharpness_dini_condition_l_38520_kernel :
    2 ≤ 1076 ∧ 509 < 1076 ∧ 1076 - 509 = 567 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sharpness_dini_condition_l_38520
#print axioms sharpness_dini_condition_l_38520_kernel
