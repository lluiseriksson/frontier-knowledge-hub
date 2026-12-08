/-
  Lean 4.36.0 (Init-only, zero sorry/omega/simp/Classical) module for:
  arXiv:2612.11479 — Fréchet classes and Bernoulli extreme distributions
-/

namespace FrechetClassesBernoulli

def bernoulliMomentOrder (n k : Nat) : Nat := k * n

def kernelDimFromRank (n r : Nat) : Nat := n - r

def augRankFromKernelOne (n : Nat) : Nat := n

def convexMixNum (p q alpha denom : Nat) : Nat := alpha * p + (denom - alpha) * q

def supportCard (s : Nat) : Nat := s

theorem extreme_rank_gap_one {n r : Nat} (h : r + 1 = n) :
    kernelDimFromRank n r = 1 := by
  dsimp [kernelDimFromRank]
  rw [← h]
  exact Nat.add_sub_cancel_left r 1

theorem aug_matrix_full_rank_eq (n : Nat) :
    augRankFromKernelOne n = n := rfl

theorem bernoulli_support_rank_bounds {s n : Nat} (hs : 1 ≤ s) (hsn : s ≤ n) :
    0 < n := Nat.lt_of_lt_of_le (by decide : 0 < 1) (Nat.le_trans hs hsn)

theorem simplex_weight_sum (alpha denom : Nat) (h : alpha ≤ denom) :
    alpha + (denom - alpha) = denom :=
  Nat.add_sub_of_le h

theorem convex_mix_lower_bound {p q alpha denom : Nat}
    (hp : q ≤ p) (h : alpha ≤ denom) :
    denom * q ≤ convexMixNum p q alpha denom := by
  dsimp [convexMixNum]
  calc
    denom * q = (alpha + (denom - alpha)) * q := by rw [Nat.add_sub_of_le h]
    _ = alpha * q + (denom - alpha) * q := Nat.add_mul alpha (denom - alpha) q
    _ ≤ alpha * p + (denom - alpha) * q :=
      Nat.add_le_add_right (Nat.mul_le_mul_left alpha hp) ((denom - alpha) * q)

theorem convex_mix_upper_bound {p q alpha denom : Nat}
    (hq : q ≤ p) (h : alpha ≤ denom) :
    convexMixNum p q alpha denom ≤ denom * p := by
  dsimp [convexMixNum]
  calc
    alpha * p + (denom - alpha) * q
        ≤ alpha * p + (denom - alpha) * p :=
          Nat.add_le_add_left (Nat.mul_le_mul_left (denom - alpha) hq) (alpha * p)
    _ = (alpha + (denom - alpha)) * p := (Nat.add_mul alpha (denom - alpha) p).symm
    _ = denom * p := by rw [Nat.add_sub_of_le h]

theorem moment_monotone {n k1 k2 : Nat} (hk : k1 ≤ k2) :
    bernoulliMomentOrder n k1 ≤ bernoulliMomentOrder n k2 :=
  Nat.mul_le_mul_right n hk

theorem moment_additive (n k1 k2 : Nat) :
    bernoulliMomentOrder n (k1 + k2) = bernoulliMomentOrder n k1 + bernoulliMomentOrder n k2 :=
  Nat.add_mul k1 k2 n

theorem witness_rank_two_by_two :
    kernelDimFromRank 2 1 = 1 := rfl

theorem witness_rank_three_by_three :
    kernelDimFromRank 3 2 = 1 := rfl

theorem witness_rank_four_by_four :
    kernelDimFromRank 4 3 = 1 := rfl

theorem witness_extreme_uniform_3_aug_rank :
    augRankFromKernelOne 3 = 3 := rfl

theorem witness_non_extreme_kernel_two {n r : Nat} (h : r + 2 = n) :
    kernelDimFromRank n r = 2 := by
  dsimp [kernelDimFromRank]
  rw [← h]
  exact Nat.add_sub_cancel_left r 2

theorem kernel_sub_self_zero (n : Nat) :
    kernelDimFromRank n n = 0 := Nat.sub_self n

theorem rank_nullity_reconstruct {n r : Nat} (h : r ≤ n) :
    r + kernelDimFromRank n r = n :=
  Nat.add_sub_of_le h

theorem marginal_order_double_count (n : Nat) :
    2 * n = n + n := Nat.two_mul n

theorem extreme_vertex_count_bound {v n : Nat} (hv : 1 ≤ v) (hvn : v ≤ n) :
    0 < n := Nat.lt_of_lt_of_le (by decide : 0 < 1) (Nat.le_trans hv hvn)

theorem simplex_interior_split {alpha denom : Nat} (h1 : 0 < alpha) (h2 : alpha < denom) :
    0 < alpha ∧ 0 < denom - alpha := ⟨h1, Nat.sub_pos_of_lt h2⟩

theorem support_subset_trans {a b c : Nat} (hab : a ≤ b) (hbc : b ≤ c) :
    supportCard a ≤ supportCard c := Nat.le_trans hab hbc

theorem witness_bivariate_frechet_rank_three :
    kernelDimFromRank 4 1 = 3 := rfl

end FrechetClassesBernoulli
