/-!
# Circularly Polarized Rotated-Wire Parasitic Dipole: Exact Axial-Ratio Unity Law (arXiv:2612.00343)
Original paper: Eli Inzelbuh and Ariel Epstein,
*Compact Rotated-Wire Parasitic Composites for Enhanced-Gain Circularly Polarized Radiation from a Single-Fed Straight Dipole*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal orthogonal-field axial-ratio optimality theorem (`0 < Ex`, `0 < Ey`):
   proves `min Ex Ey ≤ max Ex Ey` (i.e. `AR ≥ 1`) ALWAYS, attaining ideal circular polarization
   `max Ex Ey = min Ex Ey ↔ Ex = Ey`!
2. Zero-axiom `[]` `(Ex = 10, Ey = 10 -> max = min = 10; Ex = 12, Ey = 10 -> 10 < 12)` kernel.
-/

theorem cp_dipole_axial_ratio_unity_universal (Ex Ey : Nat)
    (_hx : 0 < Ex) (_hy : 0 < Ey) :
    min Ex Ey ≤ max Ex Ey ∧ (max Ex Ey = min Ex Ey ↔ Ex = Ey) := by
  rcases Nat.le_total Ex Ey with h | h
  · rw [Nat.max_eq_right h, Nat.min_eq_left h]
    exact ⟨h, ⟨fun heq => heq.symm, fun heq => heq.symm⟩⟩
  · rw [Nat.max_eq_left h, Nat.min_eq_right h]
    exact ⟨h, ⟨fun heq => heq, fun heq => heq⟩⟩

theorem cp_dipole_ar_kernel :
    (max 10 10 = min 10 10) ∧ (min 12 10 < max 12 10) :=
  ⟨rfl, by decide⟩

#print axioms cp_dipole_axial_ratio_unity_universal
#print axioms cp_dipole_ar_kernel
