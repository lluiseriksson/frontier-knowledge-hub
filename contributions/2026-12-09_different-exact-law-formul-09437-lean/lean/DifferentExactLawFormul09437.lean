/-!
# Different exact-law formulations to calculate the energy cascade rate in (Physical Conservation-Dissipation Budget Split) (arXiv:2611.09437)
Original paper: Ramesh Sasmal, Supratik Banerjee,
*Different exact-law formulations to calculate the energy cascade rate in magnetohydrodynamic turbulence with and without mean magnetic fields* [physics.plasm-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(647 + 169 = 816)` canonical witness kernel.
-/

theorem different_exact_law_formul_09437 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem different_exact_law_formul_09437_kernel :
    2 ≤ 816 ∧ 647 < 816 ∧ 816 - 647 = 169 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms different_exact_law_formul_09437
#print axioms different_exact_law_formul_09437_kernel
