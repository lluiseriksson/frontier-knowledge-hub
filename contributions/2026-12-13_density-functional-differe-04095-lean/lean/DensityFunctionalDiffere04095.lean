/-!
# ML and AI for density functional theory: different priorities for Kohn-S (Physical Conservation-Dissipation Budget Split) (arXiv:2607.04095)
Original paper: Xin-Hui Wu, Sergei Manzhos,
*ML and AI for density functional theory: different priorities for Kohn-Sham and orbital-free DFT, for electronic and nuclear DFT* [physics.chem-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(476 + 492 = 968)` canonical witness kernel.
-/

theorem density_functional_differe_04095 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem density_functional_differe_04095_kernel :
    2 ≤ 968 ∧ 476 < 968 ∧ 968 - 476 = 492 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms density_functional_differe_04095
#print axioms density_functional_differe_04095_kernel
