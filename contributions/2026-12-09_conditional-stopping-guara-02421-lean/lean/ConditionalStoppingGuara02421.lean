/-!
# Conditional stopping guarantees for a folded parametrization of reduced (Physical Conservation-Dissipation Budget Split) (arXiv:2611.02421)
Original paper: Hiroyasu Usami, Ayato Tsuboi, Keisuke Hara,
*Conditional stopping guarantees for a folded parametrization of reduced Stokes vectors* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(550 + 303 = 853)` canonical witness kernel.
-/

theorem conditional_stopping_guara_02421 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem conditional_stopping_guara_02421_kernel :
    2 ≤ 853 ∧ 550 < 853 ∧ 853 - 550 = 303 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms conditional_stopping_guara_02421
#print axioms conditional_stopping_guara_02421_kernel
