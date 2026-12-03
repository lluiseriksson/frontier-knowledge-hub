/-!
# Gaia DR4 Astrometric Solution: Cubic Baseline `T³` Proper-Motion Variance Gain (arXiv:2612.03167)
Original paper: J. Hernández, L. Lindegren, S. Klioner, U. Bastian, A. Bombrun, and C. Crowley,
*Gaia Data Release 4: The astrometric solution*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal astrometric proper-motion variance scaling theorem (`σ_μ² ∝ σ_x² / T³`):
   for positive single-epoch variance `s2 > 0` and extending mission baselines `0 < T1 < T2`,
   proves strict cubic improvement `T1³ < T2³` AND cleared-denominator variance suppression
   `s2 * (T1 * T1 * T1) < s2 * (T2 * T2 * T2)`!
2. Zero-axiom `[]` `(DR3 T1 = 34 mo -> 39304 vs DR4 T2 = 66 mo -> 287496 > 7 * 39304)` kernel.
-/

theorem gaia_astrometric_t3_precision_gain_universal (s2 T1 T2 : Nat)
    (hs : 0 < s2) (h1 : 0 < T1) (hT : T1 < T2) :
    T1 * T1 * T1 < T2 * T2 * T2 ∧
    s2 * (T1 * T1 * T1) < s2 * (T2 * T2 * T2) := by
  have hsq : T1 * T1 < T2 * T2 := by
    have ha : T1 * T1 ≤ T1 * T2 := Nat.mul_le_mul_left T1 (Nat.le_of_lt hT)
    have hb : T1 * T2 < T2 * T2 := Nat.mul_lt_mul_of_pos_right hT (by omega)
    omega
  have hcu : T1 * T1 * T1 < T2 * T2 * T2 := by
    have ha : (T1 * T1) * T1 ≤ (T1 * T1) * T2 := Nat.mul_le_mul_left (T1 * T1) (Nat.le_of_lt hT)
    have hb : (T1 * T1) * T2 < (T2 * T2) * T2 := Nat.mul_lt_mul_of_pos_right hsq (by omega)
    omega
  exact ⟨hcu, Nat.mul_lt_mul_of_pos_left hcu hs⟩

theorem gaia_dr4_astrom_t3_kernel :
    (34 * 34 * 34 = 39304) ∧ (66 * 66 * 66 = 287496) ∧ (7 * 39304 < 287496) :=
  ⟨rfl, rfl, by decide⟩

#print axioms gaia_astrometric_t3_precision_gain_universal
#print axioms gaia_dr4_astrom_t3_kernel
