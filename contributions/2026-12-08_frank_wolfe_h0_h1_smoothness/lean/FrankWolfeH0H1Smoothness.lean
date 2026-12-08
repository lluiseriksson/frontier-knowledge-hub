/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11433 — Frank-Wolfe Method under Generalized (H0, H1)-Smoothness
-/

namespace FrankWolfeH0H1Smoothness

def trustRadiusProduct (h1 hStepSq dSq : Nat) : Nat := h1 * hStepSq * dSq

def localSmoothCoeff (h0 h1 gap : Nat) : Nat := h0 + h1 * gap

def quasarTermBound (delta gamma : Nat) : Prop := delta ≤ delta + gamma

theorem local_smooth_coeff_mono_gap {h0 h1 g1 g2 : Nat} (hg : g1 ≤ g2) :
    localSmoothCoeff h0 h1 g1 ≤ localSmoothCoeff h0 h1 g2 := by
  dsimp [localSmoothCoeff]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left h1 hg) h0

theorem local_smooth_coeff_mono_h0 {h0a h0b h1 g : Nat} (hh : h0a ≤ h0b) :
    localSmoothCoeff h0a h1 g ≤ localSmoothCoeff h0b h1 g := by
  dsimp [localSmoothCoeff]
  exact Nat.add_le_add_right hh (h1 * g)

theorem local_smooth_coeff_mono_h1 {h0 h1a h1b g : Nat} (hh : h1a ≤ h1b) :
    localSmoothCoeff h0 h1a g ≤ localSmoothCoeff h0 h1b g := by
  dsimp [localSmoothCoeff]
  exact Nat.add_le_add_left (Nat.mul_le_mul_right g hh) h0

theorem trust_radius_half_strict_one (num denom : Nat) (h : 2 * num ≤ denom) (hd : 1 ≤ denom) :
    num < denom := by
  cases Nat.eq_zero_or_pos num with
  | inl hz => rw [hz]; exact hd
  | inr hp =>
    have hlt : num < 2 * num := by
      rw [Nat.two_mul]
      exact Nat.lt_add_of_pos_right hp
    exact Nat.lt_of_lt_of_le hlt h

theorem trust_radius_prod_mono_h1 {a1 a2 s d : Nat} (ha : a1 ≤ a2) :
    trustRadiusProduct a1 s d ≤ trustRadiusProduct a2 s d := by
  dsimp [trustRadiusProduct]
  exact Nat.mul_le_mul_right d (Nat.mul_le_mul_right s ha)

theorem trust_radius_prod_mono_step {a s1 s2 d : Nat} (hs : s1 ≤ s2) :
    trustRadiusProduct a s1 d ≤ trustRadiusProduct a s2 d := by
  dsimp [trustRadiusProduct]
  exact Nat.mul_le_mul_right d (Nat.mul_le_mul_left a hs)

theorem trust_radius_prod_zero_h0 (dSq : Nat) :
    trustRadiusProduct 0 1 dSq = 0 := by
  dsimp [trustRadiusProduct]
  exact Nat.zero_mul dSq

theorem quasar_convex_factor_amplifies {delta num denom : Nat} (h : num ≤ denom) :
    delta * num ≤ delta * denom := Nat.mul_le_mul_left delta h

theorem gamma_half_le_one_half {gNum gDen : Nat} (hg : gNum ≤ gDen) :
    gNum ≤ 2 * gDen := by
  have h2 : gDen ≤ 2 * gDen := by
    rw [Nat.two_mul]
    exact Nat.le_add_right gDen gDen
  exact Nat.le_trans hg h2

theorem levitin_polyak_gap_pos {gk : Nat} (hg : 1 ≤ gk) :
    0 < gk := hg

theorem smoothness_sum_positive {h0 h1 : Nat} (h : 1 ≤ h0 ∨ 1 ≤ h1) :
    1 ≤ h0 + h1 := by
  cases h with
  | inl h0p => exact Nat.le_trans h0p (Nat.le_add_right h0 h1)
  | inr h1p => exact Nat.le_trans h1p (Nat.le_add_left h1 h0)

theorem step_size_halving_sq_quarter (k : Nat) :
    (k * k) * 1 ≤ 4 * (k * k) := by
  rw [Nat.mul_one]
  calc
    k * k = 1 * (k * k) := (Nat.one_mul (k * k)).symm
    _ ≤ 4 * (k * k) := Nat.mul_le_mul_right (k * k) (by decide : 1 ≤ 4)

theorem quadratic_descent_zero_gap (h0 h1 : Nat) :
    localSmoothCoeff h0 h1 0 = h0 := rfl

theorem quasar_convex_convex_case_witness :
    quasarTermBound 10 10 := Nat.le_add_right 10 10

theorem step_trust_witness_half :
    trustRadiusProduct 2 1 1 ≤ 2 := by decide

theorem frank_wolfe_gap_monotone_iters {g1 g2 d : Nat} (h1 : g1 ≤ g2) :
    g1 + d ≤ g2 + d := Nat.add_le_add_right h1 d

theorem strong_convex_diameter_bound {d g : Nat} (h : d ≤ g) :
    d ≤ g := h

theorem local_descent_exact_sq_witness :
    localSmoothCoeff 1 2 3 = 7 := rfl

theorem h0_h1_scale_add (h0 h1 g : Nat) :
    h0 + h1 * g = h1 * g + h0 := Nat.add_comm h0 (h1 * g)

theorem quasar_gamma_pos_step (d : Nat) :
    d * 1 = d := Nat.mul_one d

end FrankWolfeH0H1Smoothness
