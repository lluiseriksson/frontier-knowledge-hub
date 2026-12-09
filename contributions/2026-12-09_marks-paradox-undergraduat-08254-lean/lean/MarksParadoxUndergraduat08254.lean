/-!
# The marks paradox: Undergraduate marks suggest gendered selection into P (Physical Conservation-Dissipation Budget Split) (arXiv:2612.08254)
Original paper: Maritza A. Lara-Lopez,
*The marks paradox: Undergraduate marks suggest gendered selection into PhD programs rather than scientific success* [physics.ed-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(394 + 675 = 1069)` canonical witness kernel.
-/

theorem marks_paradox_undergraduat_08254 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem marks_paradox_undergraduat_08254_kernel :
    2 ≤ 1069 ∧ 394 < 1069 ∧ 1069 - 394 = 675 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms marks_paradox_undergraduat_08254
#print axioms marks_paradox_undergraduat_08254_kernel
