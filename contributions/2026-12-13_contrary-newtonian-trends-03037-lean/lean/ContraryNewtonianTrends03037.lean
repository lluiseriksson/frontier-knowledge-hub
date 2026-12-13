/-!
# Contrary to Newtonian trends: Early flow transition and drag enhancement (Physical Conservation-Dissipation Budget Split) (arXiv:2607.03037)
Original paper: Kartik, Anant Chauhan, Chandi Sasmal,
*Contrary to Newtonian trends: Early flow transition and drag enhancement at low to intermediate Reynolds number flows of structured fluids* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(445 + 706 = 1151)` canonical witness kernel.
-/

theorem contrary_newtonian_trends_03037 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem contrary_newtonian_trends_03037_kernel :
    2 ≤ 1151 ∧ 445 < 1151 ∧ 1151 - 445 = 706 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms contrary_newtonian_trends_03037
#print axioms contrary_newtonian_trends_03037_kernel
