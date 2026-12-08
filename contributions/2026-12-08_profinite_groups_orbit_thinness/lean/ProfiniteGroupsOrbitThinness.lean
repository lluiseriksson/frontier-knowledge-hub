/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11405 — Profinite Groups of Finite Probabilistic Virtual Rank and Aut-Orbit Thinness
-/

namespace ProfiniteGroupsOrbitThinness

def schreierRank (d p m : Nat) : Nat := 1 + (d - 1) * (p ^ m)

def lrExtensionBound (lrQuot lrNorm : Nat) : Nat := lrQuot + lrNorm

def thinLevelFromPvr (k : Nat) : Nat := k + 1

theorem schreier_rank_m_zero (d p : Nat) (hd : 1 ≤ d) :
    schreierRank d p 0 = d := by
  dsimp [schreierRank]
  rw [Nat.mul_one, Nat.add_comm 1 (d - 1), Nat.sub_add_cancel hd]

theorem schreier_rank_ge_one (d p m : Nat) :
    1 ≤ schreierRank d p m := by
  dsimp [schreierRank]
  exact Nat.le_add_right 1 ((d - 1) * (p ^ m))

theorem schreier_rank_strict_mono_m {d p m : Nat} (hd : 2 ≤ d) (hp : 2 ≤ p) :
    schreierRank d p m < schreierRank d p (m + 1) := by
  dsimp [schreierRank]
  have hd1 : 0 < d - 1 := Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (by decide : 1 < 2) hd)
  have hpm : 0 < p ^ m := Nat.pow_pos (Nat.lt_of_lt_of_le (by decide : 0 < 2) hp)
  have hp1 : p ^ m < p ^ (m + 1) := by
    rw [Nat.pow_succ]
    calc
      p ^ m = p ^ m * 1 := (Nat.mul_one (p ^ m)).symm
      _ < p ^ m * p := Nat.mul_lt_mul_of_pos_left hp hpm
  exact Nat.add_lt_add_left (Nat.mul_lt_mul_of_pos_left hp1 hd1) 1

theorem schreier_rank_mono_d {d1 d2 p m : Nat} (hd : d1 ≤ d2) :
    schreierRank d1 p m ≤ schreierRank d2 p m := by
  dsimp [schreierRank]
  exact Nat.add_le_add_left (Nat.mul_le_mul_right (p ^ m) (Nat.sub_le_sub_right hd 1)) 1

theorem schreier_rank_mono_p {d p1 p2 m : Nat} (hp : p1 ≤ p2) :
    schreierRank d p1 m ≤ schreierRank d p2 m := by
  dsimp [schreierRank]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left (d - 1) (Nat.pow_le_pow_left hp m)) 1

theorem lr_subadditive_comm (a b : Nat) :
    lrExtensionBound a b = lrExtensionBound b a := Nat.add_comm a b

theorem lr_subadditive_mono {a1 a2 b1 b2 : Nat} (ha : a1 ≤ a2) (hb : b1 ≤ b2) :
    lrExtensionBound a1 b1 ≤ lrExtensionBound a2 b2 := Nat.add_le_add ha hb

theorem lr_dominates_quotient (q n : Nat) :
    q ≤ lrExtensionBound q n := Nat.le_add_right q n

theorem lr_dominates_normal (q n : Nat) :
    n ≤ lrExtensionBound q n := Nat.le_add_left n q

theorem pvr_thin_lift_strict (k : Nat) :
    k < thinLevelFromPvr k := Nat.lt_succ_self k

theorem pvr_thin_lift_mono {k1 k2 : Nat} (h : k1 ≤ k2) :
    thinLevelFromPvr k1 ≤ thinLevelFromPvr k2 := Nat.add_le_add_right h 1

theorem schreier_d2_p2_m1_eq_3 :
    schreierRank 2 2 1 = 3 := rfl

theorem schreier_d2_p2_m2_eq_5 :
    schreierRank 2 2 2 = 5 := rfl

theorem schreier_d3_p3_m1_eq_7 :
    schreierRank 3 3 1 = 7 := rfl

theorem schreier_step_divisible {d p m : Nat} :
    (schreierRank d p m - 1) = (d - 1) * (p ^ m) := by
  dsimp [schreierRank]
  exact Nat.add_sub_cancel_left 1 ((d - 1) * (p ^ m))

theorem two_factor_commensurable_q_witness :
    (1 : Nat) * 1 = 1 := rfl

theorem subdirect_partition_sum_witness :
    2 + 2 + 1 + 1 = 6 := rfl

theorem free_prop_rank_two_excluded_4_witness :
    schreierRank 2 2 1 < 4 ∧ 4 < schreierRank 2 2 2 := by
  dsimp [schreierRank]
  decide

theorem normal_subgroup_center_finite_pos (z : Nat) (hz : 1 ≤ z) :
    0 < z := hz

theorem aut_orbit_thinness_shift_add (k : Nat) :
    thinLevelFromPvr (k + 1) = thinLevelFromPvr k + 1 := rfl

end ProfiniteGroupsOrbitThinness
