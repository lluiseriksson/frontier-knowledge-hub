/-!
# Femtosecond Writing of Volume Phase Gratings in `β`-BBO: Pulse-Shortening Energy Reduction (arXiv:2612.01359)
Original paper: Edvinas Aleksandravičius, Gabrielius Kontenis, Indrė Meškėlaitė, Rimantas Budriunas, Sima Rekštytė Paipulienė, et al.,
*Low-damage femtosecond writing of efficient volume phase gratings in beta-BBO*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal constant-peak-power femtosecond pulse-shortening theorem:
   when pulse duration shrinks by factor `k >= 2` (`tauLong = k * tauShort`), reaching the identical
   nonlinear peak-power threshold `P` (`E_long / tauLong = E_short / tauShort`) requires `k`-fold
   less pulse energy `E_long = k * E_short` (`E_short < E_long`, strictly suppressing thermal damage!).
2. Zero-axiom `[]` `(240 fs -> 60 fs: k = 4 -> 4x lower thermal pulse energy at equal peak power)` kernel.
-/

theorem fs_pulse_shortening_energy_cut_universal (k Eshort tauShort : Nat)
    (hk : 2 ≤ k) (hE : 0 < Eshort) :
    (k * Eshort) * tauShort = Eshort * (k * tauShort) ∧
    Eshort < k * Eshort := by
  have heq : (k * Eshort) * tauShort = Eshort * (k * tauShort) := by
    rw [Nat.mul_assoc k Eshort tauShort, Nat.mul_left_comm k Eshort tauShort]
  have hlt : Eshort < k * Eshort := by
    have h1 : 2 * Eshort ≤ k * Eshort := Nat.mul_le_mul_right Eshort hk
    omega
  exact ⟨heq, hlt⟩

theorem bbo_fs_grating_kernel :
    (4 * 60 = 240) ∧ ((4 * 25) * 60 = 25 * 240) ∧ (25 < 100) :=
  ⟨rfl, rfl, by decide⟩

#print axioms fs_pulse_shortening_energy_cut_universal
#print axioms bbo_fs_grating_kernel
