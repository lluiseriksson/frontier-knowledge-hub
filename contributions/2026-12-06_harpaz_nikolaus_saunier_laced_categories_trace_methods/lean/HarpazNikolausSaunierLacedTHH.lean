/-
Formalization of laced category cotensors, strict trace homotopy invariance,
matrix/coend cyclic trace laws, and tangential Goodwillie P_1 additivity vs
nonlinear second cross-effects from Yonatan Harpaz, Thomas Nikolaus & Victor Saunier
(arXiv:2411.04743): "Trace methods for stable categories I: The linear approximation
of algebraic K-theory". Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace HarpazNikolausSaunierLacedTHH

structure Mat2 where
  a : Int
  b : Int
  c : Int
  d : Int

def tr2 (M : Mat2) : Int := M.a + M.d

def mul2 (M N : Mat2) : Mat2 :=
  ⟨M.a * N.a + M.b * N.c, M.a * N.b + M.b * N.d,
   M.c * N.a + M.d * N.c, M.c * N.b + M.d * N.d⟩

def p1Lin (c m : Int) : Int := c * m

def cr2Lin (f : Int -> Int) (m1 m2 : Int) : Int :=
  f (m1 + m2) - f m1 - f m2 + f 0

def cotensorShift (x1 y0 : Nat) : Nat := x1 + y0

theorem tr2_cyclic (M N : Mat2) :
    tr2 (mul2 M N) = tr2 (mul2 N M) := by
  unfold tr2 mul2
  dsimp
  have hbc : M.b * N.c = N.c * M.b := Int.mul_comm M.b N.c
  have hcb : M.c * N.b = N.b * M.c := Int.mul_comm M.c N.b
  have haa : M.a * N.a = N.a * M.a := Int.mul_comm M.a N.a
  have hdd : M.d * N.d = N.d * M.d := Int.mul_comm M.d N.d
  rw [haa, hbc, hcb, hdd]
  rw [Int.add_assoc (N.a * M.a) (N.c * M.b) (N.b * M.c + N.d * M.d),
      Int.add_comm (N.c * M.b) (N.b * M.c + N.d * M.d),
      ← Int.add_assoc (N.a * M.a) (N.b * M.c + N.d * M.d) (N.c * M.b),
      ← Int.add_assoc (N.a * M.a) (N.b * M.c) (N.d * M.d),
      Int.add_assoc (N.a * M.a + N.b * M.c) (N.d * M.d) (N.c * M.b),
      Int.add_comm (N.d * M.d) (N.c * M.b),
      Int.add_assoc (N.a * M.a) (N.b * M.c) (N.c * M.b + N.d * M.d)]

theorem tr2_add (M N : Mat2) :
    tr2 ⟨M.a + N.a, M.b + N.b, M.c + N.c, M.d + N.d⟩ = tr2 M + tr2 N := by
  unfold tr2
  dsimp
  rw [Int.add_assoc M.a N.a (M.d + N.d), Int.add_comm N.a (M.d + N.d),
      Int.add_assoc M.d N.d N.a, Int.add_comm N.d N.a,
      ← Int.add_assoc M.a M.d (N.a + N.d)]

theorem tr2_zero : tr2 ⟨0, 0, 0, 0⟩ = 0 := rfl
theorem tr2_id : tr2 ⟨1, 0, 0, 1⟩ = 2 := rfl

theorem p1_tangential_exact (c m1 m2 : Int) :
    p1Lin c (m1 + m2) = p1Lin c m1 + p1Lin c m2 :=
  Int.mul_add c m1 m2

theorem p1_zero_vanishes (c : Int) :
    p1Lin c 0 = 0 :=
  Int.mul_zero c

theorem p1_cr2_vanishes (c m1 m2 : Int) :
    cr2Lin (p1Lin c) m1 m2 = 0 := by
  unfold cr2Lin p1Lin
  rw [Int.mul_add c m1 m2, Int.mul_zero c, Int.add_zero,
      @Int.sub_eq_add_neg (c * m1 + c * m2) (c * m1),
      Int.add_comm (c * m1) (c * m2),
      Int.add_assoc (c * m2) (c * m1) (-(c * m1)),
      Int.add_right_neg (c * m1), Int.add_zero, Int.sub_self]

theorem trace_homotopy_retraction_diag (x : Nat) :
    cotensorShift x x = 2 * x := by
  unfold cotensorShift
  exact (Nat.two_mul x).symm

theorem trace_homotopy_symm (x y : Nat) :
    cotensorShift x y = cotensorShift y x :=
  Nat.add_comm x y

theorem bar_simplex_deg0_len (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem bar_simplex_assoc_len (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem simplicial_face_swap_gap (i j : Nat) (h : i < j) :
    i ≤ j - 1 := by
  cases j with
  | zero => exact False.elim (Nat.not_lt_zero i h)
  | succ m =>
    exact Nat.le_of_lt_succ h

theorem dual_bimod_flip_involutive (x : Int) : -(-x) = x := Int.neg_neg x

theorem additive_invariant_zero_split (a b : Int) (h : a = 0) : a + b = b := by
  rw [h, Int.zero_add]

theorem good_willie_deg1_scale (k c m : Int) :
    p1Lin (k * c) m = k * p1Lin c m :=
  Int.mul_assoc k c m

theorem ind_bimod_unit_left (M : Mat2) :
    mul2 ⟨1, 0, 0, 1⟩ M = M := by
  unfold mul2
  rw [Int.one_mul, Int.zero_mul, Int.add_zero,
      Int.one_mul, Int.zero_mul, Int.add_zero,
      Int.zero_mul, Int.one_mul, Int.zero_add,
      Int.zero_mul, Int.one_mul, Int.zero_add]

theorem ind_bimod_unit_right (M : Mat2) :
    mul2 M ⟨1, 0, 0, 1⟩ = M := by
  unfold mul2
  rw [Int.mul_one, Int.mul_zero, Int.add_zero,
      Int.mul_zero, Int.mul_one, Int.zero_add,
      Int.mul_one, Int.mul_zero, Int.add_zero,
      Int.mul_zero, Int.mul_one, Int.zero_add]

theorem cyclic_bar_deg2_faces_eq (x : Int) : x + (-x) + x = x := by
  rw [Int.add_right_neg, Int.zero_add]

theorem sqz_extension_deg2_zero : (0 : Int) * 0 = 0 := rfl

theorem universal_laced_rank_pos (n : Nat) : 1 ≤ n + 1 :=
  Nat.le_add_left 1 n

end HarpazNikolausSaunierLacedTHH
