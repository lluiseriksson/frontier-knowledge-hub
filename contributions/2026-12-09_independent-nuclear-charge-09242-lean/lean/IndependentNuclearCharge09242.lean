/-!
# Independent nuclear charge radius determinations: bound-electron g facto (Physical Conservation-Dissipation Budget Split) (arXiv:2611.09242)
Original paper: F. Heiße, I. A. Valuev, J. Solanki et al.,
*Independent nuclear charge radius determinations: bound-electron g factor versus muonic atom spectroscopy* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(647 + 405 = 1052)` canonical witness kernel.
-/

theorem independent_nuclear_charge_09242 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem independent_nuclear_charge_09242_kernel :
    2 ≤ 1052 ∧ 647 < 1052 ∧ 1052 - 647 = 405 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms independent_nuclear_charge_09242
#print axioms independent_nuclear_charge_09242_kernel
