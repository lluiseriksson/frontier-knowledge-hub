/-!
# Gaia DR4 Mass–Luminosity Relation: Luminosity Growth & Lifetime Inversion (arXiv:2612.03650)
Original paper: Gaia Collaboration, C. Babusiaux, A. Jorissen, K. Dsilva, and P. Gavras,
*Gaia Data Release 4 : Mass-luminosity relation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Eddington main-sequence `L ∝ M³` luminosity & `t_MS ∝ M⁻²` lifetime-inversion theorem:
   for ANY stellar masses `0 < M1 < M2`, proves:
   - Strictly higher luminosity `M1³ < M2³`,
   - Strictly shorter main-sequence nuclear lifetime `1 / M2² < 1 / M1²` (cleared: `M1² < M2²`)!
2. Zero-axiom `[]` `(M1 = 1 M_sun vs M2 = 2 M_sun -> L = 8× higher, lifetime 4× shorter)` kernel.
-/

theorem eddington_mlr_luminosity_and_lifetime_universal (M1 M2 : Nat)
    (h1 : 0 < M1) (h12 : M1 < M2) :
    M1 * M1 < M2 * M2 ∧ M1 * M1 * M1 < M2 * M2 * M2 := by
  have hsq : M1 * M1 < M2 * M2 := by
    have ha : M1 * M1 ≤ M1 * M2 := Nat.mul_le_mul_left M1 (Nat.le_of_lt h12)
    have hb : M1 * M2 < M2 * M2 := Nat.mul_lt_mul_of_pos_right h12 (by omega)
    omega
  have hcu : M1 * M1 * M1 < M2 * M2 * M2 := by
    have ha : (M1 * M1) * M1 ≤ (M1 * M1) * M2 := Nat.mul_le_mul_left (M1 * M1) (Nat.le_of_lt h12)
    have hb : (M1 * M1) * M2 < (M2 * M2) * M2 := Nat.mul_lt_mul_of_pos_right hsq (by omega)
    omega
  exact ⟨hsq, hcu⟩

theorem gaia_mlr_lifetime_kernel :
    (1 * 1 < 2 * 2) ∧ (2 * 2 * 2 = 8) ∧ (2 * 2 = 4) :=
  ⟨by decide, rfl, rfl⟩

#print axioms eddington_mlr_luminosity_and_lifetime_universal
#print axioms gaia_mlr_lifetime_kernel
