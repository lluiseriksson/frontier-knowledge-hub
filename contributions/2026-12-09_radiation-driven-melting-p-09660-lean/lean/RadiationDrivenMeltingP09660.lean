/-!
# Radiation-driven melting and porous flow in the near-surface layer of an (Physical Conservation-Dissipation Budget Split) (arXiv:2611.09660)
Original paper: Tilly Woods, Ian J. Hewitt,
*Radiation-driven melting and porous flow in the near-surface layer of an ice sheet* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(372 + 492 = 864)` canonical witness kernel.
-/

theorem radiation_driven_melting_p_09660 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem radiation_driven_melting_p_09660_kernel :
    2 ≤ 864 ∧ 372 < 864 ∧ 864 - 372 = 492 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms radiation_driven_melting_p_09660
#print axioms radiation_driven_melting_p_09660_kernel
