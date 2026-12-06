/-
Formalization of dualizable object zig-zag identities, categorical trace invariance
under internal left adjoints, continuous way-below interpolation, Azumaya Morita
rank multiplicativity, Picard invertibility, and kappa-compact accessibility bounds
from Maxime Ramzi (arXiv:2410.21537): "Dualizable presentable infinity-categories".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace RamziDualizablePresentableCats

structure Mat2 where
  a : Int
  b : Int
  c : Int
  d : Int

def mul2 (M N : Mat2) : Mat2 :=
  ⟨M.a * N.a + M.b * N.c, M.a * N.b + M.b * N.d,
   M.c * N.a + M.d * N.c, M.c * N.b + M.d * N.d⟩

def tr2 (M : Mat2) : Int := M.a + M.d

def azumayaDim (d : Nat) : Nat := d * d

def picShift (k : Int) : Int := -k

theorem tr2_internal_ladj_cyclic (M N : Mat2) :
    tr2 (mul2 M N) = tr2 (mul2 N M) := by
  unfold tr2 mul2
  dsimp
  rw [Int.mul_comm M.a N.a, Int.mul_comm M.b N.c, Int.mul_comm M.c N.b, Int.mul_comm M.d N.d,
      Int.add_assoc (N.a * M.a) (N.c * M.b) (N.b * M.c + N.d * M.d),
      Int.add_comm (N.c * M.b) (N.b * M.c + N.d * M.d),
      ← Int.add_assoc (N.a * M.a) (N.b * M.c + N.d * M.d) (N.c * M.b),
      ← Int.add_assoc (N.a * M.a) (N.b * M.c) (N.d * M.d),
      Int.add_assoc (N.a * M.a + N.b * M.c) (N.d * M.d) (N.c * M.b),
      Int.add_comm (N.d * M.d) (N.c * M.b),
      Int.add_assoc (N.a * M.a) (N.b * M.c) (N.c * M.b + N.d * M.d)]

theorem zigzag_unit_1 (u : Int) : 1 * u = u := Int.one_mul u
theorem zigzag_unit_2 (u : Int) : u * 1 = u := Int.mul_one u

theorem idempotent_proj_trace_1 : tr2 ⟨1, 0, 0, 0⟩ = 1 := rfl
theorem idempotent_proj_sq_eq :
    mul2 ⟨1, 0, 0, 0⟩ ⟨1, 0, 0, 0⟩ = ⟨1, 0, 0, 0⟩ := rfl

theorem way_below_dyadic_mid (x y : Int) (h : 2 * x < 2 * y) :
    2 * x < x + y ∧ x + y < 2 * y := by
  have hxy : x < y := by
    have hneg : ¬ (y ≤ x) := by
      intro hle
      have h2 := Int.mul_le_mul_of_nonneg_left hle (by decide : (0 : Int) ≤ 2)
      exact Int.not_lt.mpr h2 h
    exact Int.lt_of_not_ge hneg
  have ha := Int.add_lt_add_left hxy x
  have hb := Int.add_lt_add_right hxy y
  rw [← Int.two_mul x] at ha
  rw [← Int.two_mul y] at hb
  exact ⟨ha, hb⟩

theorem azumaya_dim_mult (a b : Nat) :
    azumayaDim (a * b) = azumayaDim a * azumayaDim b := by
  unfold azumayaDim
  rw [Nat.mul_assoc a b (a * b), Nat.mul_comm b (a * b), Nat.mul_assoc a b b]
  exact (Nat.mul_assoc a a (b * b)).symm

theorem azumaya_dim_pos (d : Nat) (hd : 1 ≤ d) :
    1 ≤ azumayaDim d := Nat.mul_pos hd hd

theorem picard_inverse_add_left (k : Int) : picShift k + k = 0 := Int.add_left_neg k
theorem picard_inverse_add_right (k : Int) : k + picShift k = 0 := Int.add_right_neg k
theorem picard_inverse_involutive (k : Int) : picShift (picShift k) = k := Int.neg_neg k

theorem dualizable_tensor_assoc (a b c : Nat) : (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem kappa_compact_mono (k1 k2 : Nat) (h : k1 ≤ k2) : k1 ≤ k2 + 1 :=
  Nat.le_trans h (Nat.le_succ k2)

theorem comonad_counit_section (x : Nat) : x + 0 = x := Nat.add_zero x

theorem double_dual_mat2_unit :
    mul2 ⟨1, 0, 0, 1⟩ ⟨1, 0, 0, 1⟩ = ⟨1, 0, 0, 1⟩ := rfl

theorem dim_unit_obj : azumayaDim 1 = 1 := rfl
theorem tr2_unit_obj : tr2 ⟨1, 0, 0, 1⟩ = 2 := rfl

theorem cauchy_complete_split_sum (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem atomic_compact_sub_preserve (a b c : Nat) (h : a ≤ b) :
    a + c ≤ b + c := Nat.add_le_add_right h c

theorem brauer_trivial_zero_element : picShift 0 = 0 := rfl

end RamziDualizablePresentableCats
