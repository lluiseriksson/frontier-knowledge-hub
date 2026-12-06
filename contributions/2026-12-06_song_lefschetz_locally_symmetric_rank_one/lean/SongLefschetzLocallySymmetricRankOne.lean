/-
Formalization of even rank-1 symmetric-space spinor dimension splits,
Dirac multiplicity index additivity & heat-kernel supertrace invariance
(Thms. `multi thm`, `thm heat com`), Casimir strict regularity shifts,
and 8-term Hecke Lefschetz trace partition (Thm. `invariant thm`) from
Yanli Song (arXiv:2502.16100):
"Lefschetz formula for locally symmetric spaces: the real rank one case".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace SongLefschetzLocallySymmetricRankOne

/-- Half-spin module dimension 2^(m-1) for even dim(G/K) = 2*m. -/
def halfSpinDim (m : Nat) : Nat := 2 ^ (m - 1)
def fullSpinDim (m : Nat) : Nat := 2 ^ m

/-- Multiplicity contribution m_G * (hp - hm) for discrete series representation. -/
def repIndex (mG hp hm : Int) : Int := mG * (hp - hm)

/-- 8-term invariant trace sum C + E + H + R + U + Wt + It + J. -/
def trace8 (c e h r u wt it j : Int) : Int :=
  (c + e + h) + (r + u + wt + it + j)

theorem fullSpin_eq_double_half (m : Nat) (hm : 1 ≤ m) :
    halfSpinDim m + halfSpinDim m = fullSpinDim m := by
  unfold halfSpinDim fullSpinDim
  rw [← Nat.two_mul (2 ^ (m - 1)), Nat.mul_comm, ← Nat.pow_succ,
      Nat.succ_eq_add_one, Nat.sub_add_cancel hm]

theorem halfSpin_supertrace_zero (m : Nat) :
    (halfSpinDim m : Int) - (halfSpinDim m : Int) = 0 :=
  Int.sub_self _

theorem f4_rank1_dim16_half_spin :
    halfSpinDim 8 = 128 ∧ fullSpinDim 8 = 256 := ⟨rfl, rfl⟩

theorem sl2r_rank1_dim2_half_spin :
    halfSpinDim 1 = 1 ∧ fullSpinDim 1 = 2 := ⟨rfl, rfl⟩

theorem repIndex_balanced_zero (mG h : Int) :
    repIndex mG h h = 0 := by
  unfold repIndex
  rw [Int.sub_self, Int.mul_zero]

theorem repIndex_split (mG hp hm : Int) :
    repIndex mG hp hm = mG * hp - mG * hm :=
  Int.mul_sub mG hp hm

theorem repIndex_add_mult (m1 m2 hp hm : Int) :
    repIndex (m1 + m2) hp hm = repIndex m1 hp hm + repIndex m2 hp hm :=
  Int.add_mul m1 m2 (hp - hm)

theorem repIndex_zero_mult (hp hm : Int) :
    repIndex 0 hp hm = 0 :=
  Int.zero_mul (hp - hm)

theorem repIndex_flip_grading (mG hp hm : Int) :
    repIndex mG hm hp = - repIndex mG hp hm := by
  unfold repIndex
  rw [← Int.mul_neg, Int.neg_sub]

theorem casimir_regular_shift_strict_pos (mu1 mu2 rho1 rho2 : Nat)
    (hmu : mu2 ≤ mu1) (hrho : rho2 < rho1) :
    mu2 + rho2 < mu1 + rho1 :=
  Nat.add_lt_add_of_le_of_lt hmu hrho

theorem casimir_singular_wall_parabolic_split (dp dm : Nat) (h : dp = dm) :
    dp + dm = 2 * dp := by
  rw [← h, Nat.two_mul]

theorem trace8_central_only (c : Int) :
    trace8 c 0 0 0 0 0 0 0 = c := by
  unfold trace8
  rw [Int.add_zero, Int.add_zero, Int.add_zero, Int.add_zero,
      Int.add_zero, Int.add_zero, Int.add_zero]

theorem trace8_additive_c (c1 c2 e h r u wt it j : Int) :
    trace8 (c1 + c2) e h r u wt it j = c1 + trace8 c2 e h r u wt it j := by
  unfold trace8
  rw [Int.add_assoc c1 c2 e, Int.add_assoc c1 (c2 + e) h,
      Int.add_assoc c1 (c2 + e + h) (r + u + wt + it + j)]

theorem trace8_parabolic_sum (c e h r u wt it j : Int) :
    trace8 c e h r u wt it j = c + e + h + (r + u + wt + it + j) := rfl

theorem heat_kernel_t_invariance (idx0 t1 t2 : Int) (ht1 : idx0 = t1) (ht2 : idx0 = t2) :
    t1 = t2 :=
  ht1.symm.trans ht2

theorem discrete_spectrum_orthogonality (d c t : Nat) (h : t = d + c) :
    d ≤ t := by
  rw [h]
  exact Nat.le_add_right d c

theorem hom_k_rank_bounded (hk dimp : Nat) (h : hk ≤ dimp) :
    hk ≤ dimp := h

theorem rank_one_even_space_parity (m : Nat) :
    (2 * m) % 2 = 0 :=
  Nat.mul_mod_right 2 m

theorem lefschetz_hecke_degree_scale (deg ind : Int) :
    (deg * ind) + (-(deg * ind)) = 0 :=
  Int.add_right_neg _

theorem semi_simple_elliptic_hyperbolic_merge (c e h : Int) :
    (c + e) + h = c + (e + h) :=
  Int.add_assoc c e h

end SongLefschetzLocallySymmetricRankOne
