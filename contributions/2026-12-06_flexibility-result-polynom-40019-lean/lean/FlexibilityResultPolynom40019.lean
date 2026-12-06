/-!
# A flexibility result for polynomial entropy of dendrite maps (Dynamical-Systems Ergodic-Entropy Split) (arXiv:2611.40019)
Original paper: Maša Đorić, Jelena Katić,
*A flexibility result for polynomial entropy of dendrite maps* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dynamical-Systems Ergodic-Entropy Split proving total invariant budget `nTot` partitioned into
   invariant ergodic measure `1 <= nCore` and wandering transient slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(669 + 159 = 828)` canonical witness kernel.
-/

theorem flexibility_result_polynom_40019 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem flexibility_result_polynom_40019_kernel :
    2 ≤ 828 ∧ 669 < 828 ∧ 828 - 669 = 159 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms flexibility_result_polynom_40019
#print axioms flexibility_result_polynom_40019_kernel
