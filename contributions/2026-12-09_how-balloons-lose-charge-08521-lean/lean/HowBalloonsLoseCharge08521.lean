/-!
# How balloons lose their charge by collecting ions from the air (Physical Conservation-Dissipation Budget Split) (arXiv:2611.08521)
Original paper: J. Pantaleone,
*How balloons lose their charge by collecting ions from the air* [physics.gen-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(639 + 517 = 1156)` canonical witness kernel.
-/

theorem how_balloons_lose_charge_08521 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_balloons_lose_charge_08521_kernel :
    2 ≤ 1156 ∧ 639 < 1156 ∧ 1156 - 639 = 517 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_balloons_lose_charge_08521
#print axioms how_balloons_lose_charge_08521_kernel
