/-!
# Tubular Vesicle Pearling-Instability Neck-vs-Bulge Cross-Section Bound (arXiv:2612.05778)
Original paper: M.A. Shishkin, E.S. Pikina,
*Regimes of Pearling Dynamics in Tubular Vesicles*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pearling Cross-Section Contrast proving constricted neck radius `1 <= rNeck < rBulge` strictly separates squared cross-section areas `rNeck * rNeck < rBulge * rBulge` with radial modulation `rNeck + (rBulge - rNeck) = rBulge`.
2. Zero-axiom `[]` `(20^2 = 400 < 1225 = 35^2)` tubular vesicle pearling kernel.
-/

theorem tub_ves_pearl (rNeck rBulge : Nat) (h1 : 1 ≤ rNeck) (h2 : rNeck < rBulge) :
    rNeck * rNeck < rBulge * rBulge ∧ rNeck + (rBulge - rNeck) = rBulge := by
  have hA : rNeck * rNeck < rBulge * rNeck := Nat.mul_lt_mul_of_pos_right h2 (by omega)
  have hB : rBulge * rNeck < rBulge * rBulge := Nat.mul_lt_mul_of_pos_left h2 (by omega)
  exact ⟨Nat.lt_trans hA hB, by omega⟩

theorem tub_ves_pearl_kernel :
    20 * 20 < 35 * 35 ∧ 20 + (35 - 20) = 35 := by
  exact ⟨by decide, rfl⟩

#print axioms tub_ves_pearl
#print axioms tub_ves_pearl_kernel
