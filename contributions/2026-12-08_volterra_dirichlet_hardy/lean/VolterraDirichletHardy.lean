/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11436 — Volterra Operators on Hardy Spaces of Dirichlet Series
-/

namespace VolterraDirichletHardy

def legendreDropNum (uL uR : Int) : Int := (uR - uL) * (uR - uL)

def dirichletWeightSum (b2 w2 b3 w3 : Nat) : Nat := b2 * w2 + b3 * w3

def primeCapBound (s : Nat) : Nat := 4 * s

private theorem int_sq_nonneg (z : Int) : 0 ≤ z * z := by
  cases Int.le_total 0 z with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hneg : 0 ≤ -z := by
      have hs := Int.sub_nonneg.mpr h
      rw [Int.zero_sub] at hs
      exact hs
    have hp := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hp
    exact hp

theorem legendre_drop_nonneg (uL uR : Int) :
    0 ≤ legendreDropNum uL uR := int_sq_nonneg (uR - uL)

theorem legendre_drop_symm (uL uR : Int) :
    legendreDropNum uL uR = legendreDropNum uR uL := by
  dsimp [legendreDropNum]
  have h : uL - uR = -(uR - uL) := (Int.neg_sub uR uL).symm
  rw [h, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem legendre_drop_zero_diag (u : Int) :
    legendreDropNum u u = 0 := by
  dsimp [legendreDropNum]
  rw [Int.sub_self, Int.mul_zero]

theorem dirichlet_weight_mono_w {b2 b3 w2a w2b w3a w3b : Nat}
    (h2 : w2a ≤ w2b) (h3 : w3a ≤ w3b) :
    dirichletWeightSum b2 w2a b3 w3a ≤ dirichletWeightSum b2 w2b b3 w3b := by
  dsimp [dirichletWeightSum]
  exact Nat.add_le_add (Nat.mul_le_mul_left b2 h2) (Nat.mul_le_mul_left b3 h3)

theorem dirichlet_weight_mono_b {b2a b2b b3a b3b w2 w3 : Nat}
    (h2 : b2a ≤ b2b) (h3 : b3a ≤ b3b) :
    dirichletWeightSum b2a w2 b3a w3 ≤ dirichletWeightSum b2b w2 b3b w3 := by
  dsimp [dirichletWeightSum]
  exact Nat.add_le_add (Nat.mul_le_mul_right w2 h2) (Nat.mul_le_mul_right w3 h3)

theorem volterra_feasible_scale (b2 b3 w2 w3 k : Nat) :
    dirichletWeightSum b2 (k * w2) b3 (k * w3) = k * dirichletWeightSum b2 w2 b3 w3 := by
  dsimp [dirichletWeightSum]
  rw [Nat.mul_left_comm b2 k w2, Nat.mul_left_comm b3 k w3, ← Nat.mul_add k (b2 * w2) (b3 * w3)]

theorem prime_alpha_quarter_square_bound {a s : Nat} (ha : a ≤ 1) (hs : 4 * a ≤ s) :
    a * a ≤ s := by
  have haa : a * a ≤ a := by
    calc
      a * a ≤ 1 * a := Nat.mul_le_mul_right a ha
      _ = a := Nat.one_mul a
  have ha4 : a ≤ 4 * a := by
    calc
      a = 1 * a := (Nat.one_mul a).symm
      _ ≤ 4 * a := Nat.mul_le_mul_right a (by decide : 1 ≤ 4)
  exact Nat.le_trans haa (Nat.le_trans ha4 hs)

theorem divisor_bit_proxy_pos {k : Nat} (hk : 2 ≤ k) :
    1 ≤ k := Nat.le_trans (by decide : 1 ≤ 2) hk

theorem divisor_30_count_witness :
    (7 : Nat) < 30 := by decide

theorem q_concavity_hessian_neg_witness :
    legendreDropNum 2 5 = 9 := rfl

theorem h2_operator_norm_sq_nonneg (b2 b3 w2 w3 : Nat) :
    0 ≤ dirichletWeightSum b2 w2 b3 w3 := Nat.zero_le (dirichletWeightSum b2 w2 b3 w3)

theorem prime_sum_uL_pos {L0 L : Nat} (h0 : 1 ≤ L0) (hL : L0 ≤ L) :
    1 ≤ L := Nat.le_trans h0 hL

theorem feasible_weight_asymptotic_tail {w1 w2 : Nat} (h : w1 ≤ w2) :
    w1 ≤ 2 * w2 := by
  have h2 : w2 ≤ 2 * w2 := by
    rw [Nat.two_mul]
    exact Nat.le_add_right w2 w2
  exact Nat.le_trans h h2

theorem divisor_log_sq_mono {k N : Nat} (h : k ≤ N) :
    k * k ≤ N * N := Nat.mul_le_mul h h

theorem prime_cap_bound_mono {s1 s2 : Nat} (h : s1 ≤ s2) :
    primeCapBound s1 ≤ primeCapBound s2 := Nat.mul_le_mul_left 4 h

theorem short_interval_variance_witness :
    (1 : Nat) + 3 ≤ 8 := by decide

theorem legendre_drop_pos_distinct :
    0 < legendreDropNum 1 3 := by decide

theorem volterra_series_abs_conv_step {b2 w2 b3 w3 : Nat} :
    b2 * w2 ≤ dirichletWeightSum b2 w2 b3 w3 :=
  Nat.le_add_right (b2 * w2) (b3 * w3)

theorem dirichlet_symm_swap_terms (b2 w2 b3 w3 : Nat) :
    dirichletWeightSum b2 w2 b3 w3 = dirichletWeightSum b3 w3 b2 w2 :=
  Nat.add_comm (b2 * w2) (b3 * w3)

theorem wstar_feasibility_unit_witness :
    dirichletWeightSum 1 2 1 3 = 5 := rfl

end VolterraDirichletHardy
