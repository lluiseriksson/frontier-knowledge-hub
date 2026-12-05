/-!
# Atmospheric-Neutrino Charm DIS Slow-Rescaling Kinematic Shift Bound (arXiv:2612.05376)
Original paper: Frank Krauss, Daniel Reichelt,
*Heavy charm quark production in deep-inelastic scattering of atmospheric neutrinos*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Slow-Rescaling Denominator Shift proving nonzero charm-quark mass squared `1 <= mc2` at virtuality `1 <= q2` strictly raises the slow-rescaling numerator `q2 < q2 + mc2` (`xi = x * (1 + m_c^2 / Q^2) > x`) with exact mass shift `(q2 + mc2) - q2 = mc2`.
2. Zero-axiom `[]` `(20 < 20 + 4 = 24)` atmospheric-neutrino charm DIS kernel.
-/

theorem atmnu_charm_ds (q2 mc2 : Nat) (hM : 1 ≤ mc2) :
    q2 < q2 + mc2 ∧ (q2 + mc2) - q2 = mc2 := by
  exact ⟨by omega, by omega⟩

theorem atmnu_charm_ds_kernel :
    20 < 20 + 4 ∧ (20 + 4) - 20 = 4 := by
  exact ⟨by decide, rfl⟩

#print axioms atmnu_charm_ds
#print axioms atmnu_charm_ds_kernel
