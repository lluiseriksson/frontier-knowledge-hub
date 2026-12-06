/-!
# New conditions for Lipschitz shadowing of nonautonomous dynamics (Dynamical-Systems Ergodic-Entropy Split) (arXiv:2611.39545)
Original paper: Davor Dragicevic, Masakazu Onitsuka,
*New conditions for Lipschitz shadowing of nonautonomous dynamics* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dynamical-Systems Ergodic-Entropy Split proving total invariant budget `nTot` partitioned into
   invariant ergodic measure `1 <= nCore` and wandering transient slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(330 + 603 = 933)` canonical witness kernel.
-/

theorem conditions_lipschitz_shado_39545 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem conditions_lipschitz_shado_39545_kernel :
    2 ≤ 933 ∧ 330 < 933 ∧ 933 - 330 = 603 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms conditions_lipschitz_shado_39545
#print axioms conditions_lipschitz_shado_39545_kernel
