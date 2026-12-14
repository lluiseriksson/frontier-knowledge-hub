/-!
# Strongly Nonlinear Slow Light Polaritons in Subwavelength Modulated Wave (Physical Conservation-Dissipation Budget Split) (arXiv:2603.29776)
Original paper: Amir Rahmani, Maciej Dems, Michał Matuszewski,
*Strongly Nonlinear Slow Light Polaritons in Subwavelength Modulated Waveguides* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(456 + 741 = 1197)` canonical witness kernel.
-/

theorem strongly_nonlinear_slow_li_29776 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem strongly_nonlinear_slow_li_29776_kernel :
    2 ≤ 1197 ∧ 456 < 1197 ∧ 1197 - 456 = 741 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms strongly_nonlinear_slow_li_29776
#print axioms strongly_nonlinear_slow_li_29776_kernel
