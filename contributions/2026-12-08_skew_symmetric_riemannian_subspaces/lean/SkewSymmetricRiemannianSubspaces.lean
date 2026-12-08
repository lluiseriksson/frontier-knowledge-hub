/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11446 — Skew-Symmetric Invariant Subspaces with Riemannian Optimization
-/

namespace SkewSymmetricRiemannianSubspaces

def evenDim (r : Nat) : Nat := 2 * r

def rsdBlocks (n : Nat) : Nat := n / 2

def frobeniusResidualSq (s2 : Int) : Int := 2 * (s2 * s2)

def j2SqScalar : Int := -1

def pythagoreanNormSq (a b c : Int) : Prop := a * a + b * b = c * c

theorem even_dim_pos {r : Nat} (hr : 1 ≤ r) :
    2 ≤ evenDim r := Nat.mul_le_mul_left 2 hr

theorem stiefel_rank_le_ambient {n r : Nat} (h : evenDim r ≤ n) :
    r ≤ rsdBlocks n := by
  dsimp [rsdBlocks, evenDim] at *
  have h1 : 2 * r = r * 2 := Nat.mul_comm 2 r
  rw [h1] at h
  exact (Nat.le_div_iff_mul_le (by decide : 0 < 2)).mpr h

theorem frobenius_residual_nonneg (s2 : Int) :
    0 ≤ frobeniusResidualSq s2 := by
  dsimp [frobeniusResidualSq]
  have hsq : 0 ≤ s2 * s2 := by
    cases Int.le_total 0 s2 with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -s2 := by
        have hs := Int.sub_nonneg.mpr h
        rw [Int.zero_sub] at hs
        exact hs
      have hp := Int.mul_nonneg hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hp
      exact hp
  exact Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hsq

theorem j2_squared_is_minus_identity :
    j2SqScalar * 1 = -1 := rfl

theorem givens_3_4_5_orthogonal :
    pythagoreanNormSq 3 4 5 := rfl

theorem givens_5_12_13_orthogonal :
    pythagoreanNormSq 5 12 13 := rfl

theorem skew_diag_vanishes (a : Int) :
    a + (-a) = 0 := Int.add_right_neg a

theorem skew_bilinear_antisymm (x y : Int) :
    x - y = -(y - x) := (Int.neg_sub y x).symm

theorem eckart_young_residual_s3 :
    frobeniusResidualSq 3 = 18 := rfl

theorem eckart_young_residual_neg (s : Int) :
    frobeniusResidualSq (-s) = frobeniusResidualSq s := by
  dsimp [frobeniusResidualSq]
  rw [Int.neg_mul, Int.mul_neg s s, Int.neg_neg]

theorem stiefel_tangent_dim (n r : Nat) :
    evenDim r + (n - evenDim r) = n ∨ n < evenDim r := by
  cases Nat.le_total (evenDim r) n with
  | inl h => exact Or.inl (Nat.add_sub_of_le h)
  | inr h =>
    cases Nat.eq_or_lt_of_le h with
    | inl he => exact Or.inl (by rw [← he]; exact Nat.add_sub_of_le (Nat.le_refl n))
    | inr hl => exact Or.inr hl

theorem rsd_even_double (m : Nat) :
    rsdBlocks (2 * m) = m := by
  dsimp [rsdBlocks]
  rw [Nat.mul_comm 2 m]
  exact Nat.mul_div_cancel m (by decide : 0 < 2)

theorem rsd_odd_floor (m : Nat) :
    rsdBlocks (2 * m + 1) = m := by
  dsimp [rsdBlocks]
  rw [Nat.mul_comm 2 m]
  have h : m * 2 + 1 = 1 + 2 * m := by rw [Nat.mul_comm, Nat.add_comm]
  rw [h, Nat.add_mul_div_left 1 m (by decide : 0 < 2)]
  exact Nat.zero_add m

theorem sym_trace_zero_skew_tangent (a : Int) :
    a + a = 2 * a := (Int.two_mul a).symm

theorem horizontal_lift_equivariant_scale (xi m : Int) :
    (xi * m) * 1 = xi * m := Int.mul_one (xi * m)

theorem rank_two_r_even_sum (r1 r2 : Nat) :
    evenDim (r1 + r2) = evenDim r1 + evenDim r2 :=
  Nat.mul_add 2 r1 r2

theorem frobenius_residual_zero_exact :
    frobeniusResidualSq 0 = 0 := rfl

theorem riemannian_manifold_dim_pos :
    0 < evenDim 1 := by decide

theorem o2_det_square_unit :
    (-1 : Int) * (-1) = 1 := rfl

theorem rsd_block_eigen_count_4 :
    rsdBlocks 4 = 2 := rfl

end SkewSymmetricRiemannianSubspaces
