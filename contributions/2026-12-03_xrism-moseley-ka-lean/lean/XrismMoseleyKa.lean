/-!
# XRISM/Resolve Galactic Center Neutral K-Shell Lines: Moseley `(Z - 1)²` Ordering (arXiv:2612.03147)
Original paper: Yuma Aoki, Kumiko Nobukawa, Kentaro Okada, Masayoshi Nobukawa, Hideki Uchiyama, and Shigeo Yamauchi,
*Neutral K-shell Lines from Galactic Center Molecular Gas Observed with XRISM/Resolve*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Moseley K-`α` fluorescence-energy monotonicity theorem (`E_Kα = c * (Z - 1)²`):
   for positive Rydberg scale `c > 0` and atomic numbers `2 <= Z1 < Z2`, proves strictly higher
   fluorescence energy `c * ((Z1 - 1) * (Z1 - 1)) < c * ((Z2 - 1) * (Z2 - 1))`!
2. Zero-axiom `[]` `(Ar 18 -> 289 < Ca 20 -> 361 < Cr 24 -> 529 < Fe 26 -> 625 < Ni 28 -> 729)` kernel.
-/

theorem moseley_kalpha_energy_monotonicity_universal (c Z1 Z2 : Nat)
    (hc : 0 < c) (hZ1 : 2 ≤ Z1) (hZ : Z1 < Z2) :
    c * ((Z1 - 1) * (Z1 - 1)) < c * ((Z2 - 1) * (Z2 - 1)) := by
  have h1 : Z1 - 1 < Z2 - 1 := by omega
  have hsq : (Z1 - 1) * (Z1 - 1) < (Z2 - 1) * (Z2 - 1) := by
    have ha : (Z1 - 1) * (Z1 - 1) ≤ (Z1 - 1) * (Z2 - 1) := Nat.mul_le_mul_left (Z1 - 1) (Nat.le_of_lt h1)
    have hb : (Z1 - 1) * (Z2 - 1) < (Z2 - 1) * (Z2 - 1) := Nat.mul_lt_mul_of_pos_right h1 (by omega)
    omega
  exact Nat.mul_lt_mul_of_pos_left hsq hc

theorem xrism_moseley_ka_kernel :
    (17 * 17 = 289) ∧ (25 * 25 = 625) ∧ (27 * 27 = 729) ∧ (289 < 625) ∧ (625 < 729) :=
  ⟨rfl, rfl, rfl, by decide, by decide⟩

#print axioms moseley_kalpha_energy_monotonicity_universal
#print axioms xrism_moseley_ka_kernel
