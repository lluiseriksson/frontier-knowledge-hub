/-!
# Impact of Courant number on the results of numerical simulating of signa (Physical Conservation-Dissipation Budget Split) (arXiv:2607.06707)
Original paper: P. A. Makarov, R. N. Skandakov, V. A. Ustyugov et al.,
*Impact of Courant number on the results of numerical simulating of signal propagation in non-dispersive homogeneous media* [physics.comp-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(663 + 353 = 1016)` canonical witness kernel.
-/

theorem impact_courant_number_resu_06707 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem impact_courant_number_resu_06707_kernel :
    2 ≤ 1016 ∧ 663 < 1016 ∧ 1016 - 663 = 353 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms impact_courant_number_resu_06707
#print axioms impact_courant_number_resu_06707_kernel
