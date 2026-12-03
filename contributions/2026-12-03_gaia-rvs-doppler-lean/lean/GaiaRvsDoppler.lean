/-!
# Gaia DR4 Epoch RVS Radial Velocities: Exact Doppler Shift Trichotomy (arXiv:2612.04042)
Original paper: R. Blomme, Y. Frémat, O. Marchal, P. Sartoretti, A. Guerrier, and D. Katz,
*Gaia Data Release 4: Epoch Radial Velocity Spectrometer spectra and radial velocities*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal non-relativistic Doppler radial-velocity trichotomy theorem (`λ_obs * c = λ0 * (c + vr)`):
   for rest wavelength `lam0 > 0`, speed of light `c > 0`, and radial velocity `vr : Int`, proves:
   - Redshift equivalence `lam0 * c < lam0 * (c + vr) ↔ 0 < vr`,
   - Blueshift equivalence `lam0 * (c + vr) < lam0 * c ↔ vr < 0`,
   - Zero-velocity equivalence `lam0 * (c + vr) = lam0 * c ↔ vr = 0`!
2. Zero-axiom `[]` `(Ca II 8500 Å, c = 300000 km/s: vr = +150 redshifts, -150 blueshifts)` kernel.
-/

theorem gaia_rvs_doppler_trichotomy_universal (lam0 c vr : Int) (hlam : 0 < lam0) :
    (lam0 * c < lam0 * (c + vr) ↔ 0 < vr) ∧
    (lam0 * (c + vr) < lam0 * c ↔ vr < 0) ∧
    (lam0 * (c + vr) = lam0 * c ↔ vr = 0) := by
  have hexp : lam0 * (c + vr) = lam0 * c + lam0 * vr := Int.mul_add lam0 c vr
  rw [hexp]
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · intro h
    match Int.decLt 0 vr with
    | isTrue hp => exact hp
    | isFalse hnp =>
        have hle : lam0 * vr ≤ 0 := by
          have hn : 0 ≤ lam0 * (-vr) := Int.mul_nonneg (by omega) (by omega)
          rw [Int.mul_neg] at hn; omega
        omega
  · intro hp
    have hpos : 0 < lam0 * vr := Int.mul_pos hlam hp
    omega
  · intro h
    match Int.decLt vr 0 with
    | isTrue hn => exact hn
    | isFalse hnn =>
        have hge : 0 ≤ lam0 * vr := Int.mul_nonneg (by omega) (by omega)
        omega
  · intro hn
    have hneg : 0 < lam0 * (-vr) := Int.mul_pos hlam (by omega)
    rw [Int.mul_neg] at hneg; omega
  · intro heq
    have hz : lam0 * vr = 0 := by omega
    rcases Int.mul_eq_zero.mp hz with h | h
    · omega
    · exact h
  · intro h; rw [h, Int.mul_zero]; omega

theorem gaia_rvs_doppler_kernel :
    ((8500 * 300000 : Int) < 8500 * (300000 + 150)) ∧
    ((8500 * (300000 + (-150)) : Int) < 8500 * 300000) :=
  ⟨by decide, by decide⟩

#print axioms gaia_rvs_doppler_trichotomy_universal
#print axioms gaia_rvs_doppler_kernel
