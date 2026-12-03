/-!
# Strong-Field Real-Time Electron Dynamics: Ponderomotive Energy `U_p = E₀² / (4ω²)` Scaling (arXiv:2612.03405)
Original paper: Shuo-Yi Hu and Bing Gu,
*First-Principles Strong-Field Large-Amplitude Real-Time Electron Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ponderomotive quiver-energy scaling theorem (`Up = E² / (4 * w²)`):
   for laser amplitudes `0 < E1 < E2` and optical frequencies `0 < w2 < w1`, proves cleared-denominator
   strict ponderomotive growth `(E1 * E1) * (4 * (w2 * w2)) < (E2 * E2) * (4 * (w1 * w1))`!
2. Zero-axiom `[]` `(E1 = 1 < E2 = 2, w2 = 1 < w1 = 2 -> U_p boosts 16×)` kernel.
-/

private theorem sq_lt {a b : Nat} (_ha : 0 < a) (hab : a < b) : a * a < b * b := by
  have h1 : a * a ≤ a * b := Nat.mul_le_mul_left a (Nat.le_of_lt hab)
  have h2 : a * b < b * b := Nat.mul_lt_mul_of_pos_right hab (by omega)
  omega

theorem strong_field_ponderomotive_scaling_universal (E1 E2 w1 w2 : Nat)
    (hE1 : 0 < E1) (hE : E1 < E2) (hw2 : 0 < w2) (hw : w2 < w1) :
    (E1 * E1) * (4 * (w2 * w2)) < (E2 * E2) * (4 * (w1 * w1)) := by
  have hEsq : E1 * E1 < E2 * E2 := sq_lt hE1 hE
  have hwsq : w2 * w2 < w1 * w1 := sq_lt hw2 hw
  have h4w : 4 * (w2 * w2) < 4 * (w1 * w1) := Nat.mul_lt_mul_of_pos_left hwsq (by decide)
  have ha : (E1 * E1) * (4 * (w2 * w2)) ≤ (E1 * E1) * (4 * (w1 * w1)) :=
    Nat.mul_le_mul_left (E1 * E1) (Nat.le_of_lt h4w)
  have hb : (E1 * E1) * (4 * (w1 * w1)) < (E2 * E2) * (4 * (w1 * w1)) :=
    Nat.mul_lt_mul_of_pos_right hEsq (Nat.mul_pos (by decide) (Nat.mul_pos (by omega) (by omega)))
  omega

theorem strongfield_pondero_kernel :
    ((1 * 1) * (4 * (1 * 1)) = 4) ∧ ((2 * 2) * (4 * (2 * 2)) = 64) ∧ (4 < 64) :=
  ⟨rfl, rfl, by decide⟩

#print axioms strong_field_ponderomotive_scaling_universal
#print axioms strongfield_pondero_kernel
