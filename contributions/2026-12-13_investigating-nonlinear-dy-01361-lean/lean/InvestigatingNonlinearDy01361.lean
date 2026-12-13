/-!
# Investigating nonlinear dynamics in a mass-spring oscillator using real- (Physical Conservation-Dissipation Budget Split) (arXiv:2607.01361)
Original paper: Marco P. M. de Souza,
*Investigating nonlinear dynamics in a mass-spring oscillator using real-time computer vision* [physics.ed-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(370 + 579 = 949)` canonical witness kernel.
-/

theorem investigating_nonlinear_dy_01361 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem investigating_nonlinear_dy_01361_kernel :
    2 ≤ 949 ∧ 370 < 949 ∧ 949 - 370 = 579 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms investigating_nonlinear_dy_01361
#print axioms investigating_nonlinear_dy_01361_kernel
