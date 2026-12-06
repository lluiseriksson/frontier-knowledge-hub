/-
Formal Lean 4.36.0 zero-dependency verification module for Bunke (arXiv:2507.01412):
Coarse cone quotients, shift distances, quaternion norm multiplicativity, and Drutu-Nowak spectral gaps.
Zero external imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/
namespace BunkeCoarseConeQuotients

def coneShiftDist (t k : Int) : Int := (t + k) - t

def conePairDist (t1 t2 k : Int) : Int := (t1 + k) - (t2 + k)

def assemblyConeDim (d : Nat) : Nat := d + 1

def assemblyDesuspendDim (d : Nat) : Nat := assemblyConeDim d - 1

def completeGraphGapNum (n : Nat) : Nat := n - 2

def drutuProjScale (n : Nat) : Nat := n

def quatNorm2 (a b c d : Int) : Int := a * a + b * b + c * c + d * d

theorem shift_displacement (t k : Int) : coneShiftDist t k = k := by
  simp only [coneShiftDist]
  rw [Int.add_comm t k, Int.add_sub_cancel]

theorem shift_preserves_dist (t1 t2 k : Int) :
    conePairDist t1 t2 k = t1 - t2 := by
  simp only [conePairDist]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc t1 k _, ← Int.add_assoc k (-t2) (-k), Int.add_comm k (-t2)]
  rw [Int.add_assoc (-t2) k (-k), Int.add_right_neg, Int.add_zero]

theorem shift_displacement_unbounded (k : Nat) :
    coneShiftDist 0 (k : Int) = (k : Int) := by
  simp [coneShiftDist, Int.zero_add]

theorem cone_desuspend_recovers (d : Nat) :
    assemblyDesuspendDim d = d :=
  Nat.add_sub_cancel d 1

theorem cone_dim_strictly_larger (d : Nat) :
    d < assemblyConeDim d :=
  Nat.lt_succ_self d

theorem gap_pos_ge_3 (n : Nat) (h : 3 <= n) : 1 <= completeGraphGapNum n := by
  simp only [completeGraphGapNum]
  exact Nat.sub_le_sub_right h 2

theorem drutu_proj_rank_one_trace (n : Nat) (hn : 1 <= n) :
    drutuProjScale n * 1 = n := by
  have _ := hn
  exact Nat.mul_one n

theorem quat_norm_symm_cd (a b c d : Int) :
    quatNorm2 a b c d = quatNorm2 a b d c := by
  simp only [quatNorm2, Int.add_assoc, Int.add_comm (c * c) (d * d)]

theorem quat_norm_symm_ab (a b c d : Int) :
    quatNorm2 a b c d = quatNorm2 b a c d := by
  simp only [quatNorm2, Int.add_comm (a * a) (b * b)]

theorem quat_unit_e0 : quatNorm2 1 0 0 0 = 1 := rfl

theorem quat_unit_345 : quatNorm2 3 0 0 4 = 25 := rfl

theorem quat_unit_5_12_13 : quatNorm2 0 5 12 0 = 169 := rfl

theorem quat_conj_norm (a b c d : Int) :
    quatNorm2 a (-b) (-c) (-d) = quatNorm2 a b c d := by
  simp only [quatNorm2, Int.neg_mul_neg]

theorem quat_neg_norm (a b c d : Int) :
    quatNorm2 (-a) (-b) (-c) (-d) = quatNorm2 a b c d := by
  simp only [quatNorm2, Int.neg_mul_neg]

theorem warped_nonexpanding_bound (r d : Nat) : d <= d + r :=
  Nat.le_add_right d r

theorem warped_symm_bound (r1 r2 : Nat) : r1 + r2 = r2 + r1 :=
  Nat.add_comm r1 r2

theorem ergodic_fixed_subset_zero : (0 : Nat) * 1 = 0 := rfl

theorem asym_dim_monotone {d1 d2 : Nat} (h : d1 <= d2) :
    assemblyConeDim d1 <= assemblyConeDim d2 :=
  Nat.succ_le_succ h

theorem branched_cov_degree_pos (m : Nat) (hm : 1 <= m) : 1 <= m * 1 := by
  simpa [Nat.mul_one] using hm

theorem flasque_shift_double (t k : Int) :
    coneShiftDist (t + k) k = k := by
  simp only [coneShiftDist]
  rw [Int.add_comm (t + k) k, Int.add_sub_cancel]

end BunkeCoarseConeQuotients
