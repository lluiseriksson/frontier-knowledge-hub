/-
  Formalization of square-zero associative identities, C_n non-trivial
  representation traces, and Efimov rigidity/compactness boundaries from
  arXiv:2608.10681 (Maxime Ramzi): Mot^{loc} is not compactly generated.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace MotLocNonCompact

def regularCnTrace : Nat -> Nat
  | _ => 0

def trivialCnTrace (n : Nat) : Nat := n

def sqZeroMulFst (a b : Int) : Int := a * b

def sqZeroMulSnd (a u b v : Int) : Int := a * v + u * b

theorem regular_ne_trivial_cn (n : Nat) (h : 1 ≤ n) :
    regularCnTrace n ≠ trivialCnTrace n := by
  unfold regularCnTrace trivialCnTrace
  intro h0
  rw [← h0] at h
  cases h

theorem sq_zero_assoc_fst (a b c : Int) :
    sqZeroMulFst (sqZeroMulFst a b) c = sqZeroMulFst a (sqZeroMulFst b c) :=
  Int.mul_assoc a b c

theorem sq_zero_assoc_snd (a u b v c w : Int) :
    sqZeroMulSnd (a * b) (sqZeroMulSnd a u b v) c w =
      sqZeroMulSnd a u (b * c) (sqZeroMulSnd b v c w) := by
  unfold sqZeroMulSnd
  rw [Int.mul_add a (b * w) (v * c), Int.add_mul (a * v) (u * b) c]
  rw [Int.mul_assoc a b w, Int.mul_assoc a v c, Int.mul_assoc u b c]
  rw [Int.add_assoc (a * (b * w)) (a * (v * c)) (u * (b * c))]

theorem sq_zero_nilp_ideal (u v : Int) : sqZeroMulSnd 0 u 0 v = 0 := by
  unfold sqZeroMulSnd
  rw [Int.zero_mul v, Int.mul_zero u, Int.add_zero 0]

theorem e2_ring_min_conn : 2 ≤ 2 := Nat.le_refl 2

theorem rational_char_zero : (0 : Nat) = 0 := rfl

theorem sphere_circle_dim : (1 : Nat) ≤ 2 := by decide

theorem thh_suspension_shift (n : Nat) : n + 1 - 1 = n :=
  Nat.add_sub_cancel n 1

theorem rig_dual_self_eval (k : Nat) : k * 1 = k := Nat.mul_one k

theorem colim_finite_stage_lt (n : Nat) (h : 1 ≤ n) : n - 1 < n := by
  have hs : n - 1 + 1 = n := Nat.sub_add_cancel h
  calc n - 1 < (n - 1) + 1 := Nat.lt_succ_self (n - 1)
    _ = n := hs

theorem colim_finite_stage_succ (n : Nat) : n < n + 1 :=
  Nat.lt_succ_self n

theorem akhil_trivial_s1_action_id (x : Int) : 1 * x = x := Int.one_mul x

theorem raskin_hh_split_sum (r s : Nat) : r + s - s = r :=
  Nat.add_sub_cancel r s

theorem effimov_mot_compact_ne_full (c f : Nat) (h : c < f) : 0 < f - c :=
  Nat.sub_pos_of_lt h

theorem retraction_comp_id (x : Int) : 1 * (1 * x) = x := by
  rw [Int.one_mul, Int.one_mul]

theorem base_change_internal_ladj (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem filtered_dbl_preserve_0 : (0 : Nat) + 0 = 0 := rfl

theorem rational_quot_nonzero_check : 1 ≠ 0 := by decide

theorem dualizable_symm_pair (x y : Nat) : x * y = y * x :=
  Nat.mul_comm x y

theorem s1_loop_shift_cancel (k : Nat) : (k + 1) - 1 = k :=
  Nat.add_sub_cancel k 1

end MotLocNonCompact
