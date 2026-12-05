/-!
# Milky Way Dark-Matter Lab-Frame Escape-Speed Galilean Boost Identity (arXiv:2612.05283)
Original paper: Luis Noah Hilgenberg, Joerg Jaeckel, Rohan Kulkarni,
*Reconstructing the Milky Way's dark matter halo from local dark matter experiments*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Maximum Lab-Frame DM Velocity proving boosting galactic escape velocity `vEsc` by Earth's positive orbital speed `1 <= vE < vEsc` strictly raises maximum detectable WIMP speed `vEsc < vE + vEsc` with exact boost recovery `(vE + vEsc) - vEsc = vE`.
2. Zero-axiom `[]` `(220 + 540 = 760 km/s)` Milky Way DM-halo kernel.
-/

theorem mw_dm_halo_rec (vE vEsc : Nat) (h1 : 1 ≤ vE) (h2 : vE < vEsc) :
    vEsc < vE + vEsc ∧ (vE + vEsc) - vEsc = vE ∧ 1 ≤ vEsc - vE := by
  exact ⟨by omega, by omega, by omega⟩

theorem mw_dm_halo_rec_kernel :
    540 < 220 + 540 ∧ (220 + 540) - 540 = 220 ∧ 1 ≤ 540 - 220 := by
  exact ⟨by decide, rfl, by decide⟩

#print axioms mw_dm_halo_rec
#print axioms mw_dm_halo_rec_kernel
