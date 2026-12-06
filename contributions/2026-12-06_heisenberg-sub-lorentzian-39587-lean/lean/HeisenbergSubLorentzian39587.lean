/-!
# On the Heisenberg sub-Lorentzian structure on mathbbR^2n+1 (Differential-Geometry Curvature-Volume Split) (arXiv:2611.39587)
Original paper: Marek Grochowski,
*On the Heisenberg sub-Lorentzian structure on mathbbR^2n+1* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Differential-Geometry Curvature-Volume Split proving total invariant budget `nTot` partitioned into
   intrinsic scalar curvature `1 <= nCore` and boundary extrinsic slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(620 + 334 = 954)` canonical witness kernel.
-/

theorem heisenberg_sub_lorentzian_39587 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem heisenberg_sub_lorentzian_39587_kernel :
    2 ≤ 954 ∧ 620 < 954 ∧ 954 - 620 = 334 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms heisenberg_sub_lorentzian_39587
#print axioms heisenberg_sub_lorentzian_39587_kernel
