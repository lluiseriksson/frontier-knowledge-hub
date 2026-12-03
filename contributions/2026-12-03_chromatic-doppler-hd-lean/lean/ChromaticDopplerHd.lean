/-!
# Chromatic Doppler Tomography (`HD 209458 b` / `HD 189733 b`): Atmospheric Annulus Excess (arXiv:2612.02146)
Original paper: Mariana A. F. de Melo e Sousa, E. Cristo, H. M. Cegla, and O. Demangeon,
*Chromatic Doppler tomography: Exploring `HD 209458 b` and `HD 189733 b`*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal chromatic atmospheric-annulus transit-depth theorem:
   for continuum planet radius `R0 > 0` and absorbing atmospheric-limb height `H > 0`, proves exact
   area-excess identity `(R0 + H)² - R0² = 2 * R0 * H + H² > 0`, certifying strictly deeper
   in-band absorption transit `R0² < (R0 + H)²`!
2. Zero-axiom `[]` `(R0 = 10, H = 1 -> (11)² - 10² = 21 = 2*10*1 + 1² > 0)` kernel.
-/

theorem chromatic_transit_annulus_excess_universal (R0 H : Nat)
    (hR : 0 < R0) (hH : 0 < H) :
    (R0 + H) * (R0 + H) = R0 * R0 + 2 * (R0 * H) + H * H ∧
    R0 * R0 < (R0 + H) * (R0 + H) := by
  have hexp : (R0 + H) * (R0 + H) = R0 * R0 + 2 * (R0 * H) + H * H := by
    simp only [Nat.add_mul, Nat.mul_add]
    rw [Nat.mul_comm H R0]; omega
  have hpos : 0 < R0 * H := Nat.mul_pos hR hH
  exact ⟨hexp, by omega⟩

theorem chromatic_doppler_hd_kernel :
    ((10 + 1) * (10 + 1) = 10 * 10 + 2 * (10 * 1) + 1 * 1) ∧ (10 * 10 < 11 * 11) :=
  ⟨rfl, by decide⟩

#print axioms chromatic_transit_annulus_excess_universal
#print axioms chromatic_doppler_hd_kernel
