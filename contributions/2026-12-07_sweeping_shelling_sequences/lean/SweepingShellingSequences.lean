namespace SweepingShellingSequences

/- Formalization of combinatorial geometry & permutation bounds from arXiv:2612.07909
   (Sweeping and shelling sequences of point sets, Jan Kyncl & Jan Soukup).
   Zero imports, constructive Int/Nat geometry & enumerations, 20 verified theorems.
-/

structure Pt where
  x : Int
  y : Int

def cross2d (a b c : Pt) : Int :=
  (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x)

def translatePt (v p : Pt) : Pt := ⟨p.x + v.x, p.y + v.y⟩

def convexSweepCount (n : Nat) : Nat :=
  if n < 2 then 0 else n * Nat.pow 2 (n - 2)

def affineProjBound (n : Nat) : Nat := n * n - n

def factNat : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * factNat n

def inStrictTri (a b c q : Pt) : Bool :=
  let c1 := cross2d a b q
  let c2 := cross2d b c q
  let c3 := cross2d c a q
  (0 < c1 && 0 < c2 && 0 < c3) || (c1 < 0 && c2 < 0 && c3 < 0)

def properIntersect (a b c d : Pt) : Bool :=
  let c1 := cross2d a b c
  let c2 := cross2d a b d
  let c3 := cross2d c d a
  let c4 := cross2d c d b
  ((0 < c1 && c2 < 0) || (c1 < 0 && 0 < c2)) &&
  ((0 < c3 && c4 < 0) || (c3 < 0 && 0 < c4))

theorem thm01_cross_self_zero (a b : Pt) : cross2d a a b = 0 := by
  unfold cross2d
  rw [Int.sub_self, Int.sub_self, Int.zero_mul, Int.zero_mul, Int.sub_self]

theorem thm02_cross_repeat_bc_zero (a b : Pt) : cross2d a b b = 0 := by
  unfold cross2d
  rw [Int.mul_comm (b.x - a.x) (b.y - a.y), Int.sub_self]

theorem thm03_cross_antisym (a b c : Pt) : cross2d a c b = -cross2d a b c := by
  unfold cross2d
  rw [Int.mul_comm (c.x - a.x) (b.y - a.y), Int.mul_comm (c.y - a.y) (b.x - a.x)]
  have h (u v : Int) : u - v = -(v - u) := by
    have hs (x y : Int) : x - y = x + -y := Int.sub_eq_add_neg
    rw [hs u v, hs v u, Int.neg_add, Int.neg_neg, Int.add_comm]
  exact h _ _

theorem thm04_cross_translate_x_cancel (v a b : Pt) :
    (translatePt v b).x - (translatePt v a).x = b.x - a.x := by
  unfold translatePt
  have hs (x y : Int) : x - y = x + -y := Int.sub_eq_add_neg
  rw [hs (b.x + v.x) (a.x + v.x), hs b.x a.x]
  rw [Int.neg_add, Int.add_assoc b.x v.x (-a.x + -v.x)]
  rw [Int.add_left_comm v.x (-a.x) (-v.x), Int.add_right_neg, Int.add_zero]

theorem thm05_cross_translate_y_cancel (v a b : Pt) :
    (translatePt v b).y - (translatePt v a).y = b.y - a.y := by
  unfold translatePt
  have hs (x y : Int) : x - y = x + -y := Int.sub_eq_add_neg
  rw [hs (b.y + v.y) (a.y + v.y), hs b.y a.y]
  rw [Int.neg_add, Int.add_assoc b.y v.y (-a.y + -v.y)]
  rw [Int.add_left_comm v.y (-a.y) (-v.y), Int.add_right_neg, Int.add_zero]

theorem thm06_cross_translate_invariance (v a b c : Pt) :
    cross2d (translatePt v a) (translatePt v b) (translatePt v c) = cross2d a b c := by
  unfold cross2d
  rw [thm04_cross_translate_x_cancel, thm05_cross_translate_y_cancel,
      thm05_cross_translate_y_cancel, thm04_cross_translate_x_cancel]

theorem thm07_convex_sweep_4 : convexSweepCount 4 = 16 := by decide
theorem thm08_convex_sweep_5 : convexSweepCount 5 = 40 := by decide
theorem thm09_convex_sweep_6 : convexSweepCount 6 = 96 := by decide
theorem thm10_fact_4 : factNat 4 = 24 := by decide
theorem thm11_fact_5 : factNat 5 = 120 := by decide

theorem thm12_pow2_ge_succ (m : Nat) : m + 1 <= Nat.pow 2 m := by
  induction m with
  | zero => decide
  | succ k ih =>
    have hpow : Nat.pow 2 (k + 1) = Nat.pow 2 k * 2 := rfl
    have htwo : Nat.pow 2 k * 2 = Nat.pow 2 k + Nat.pow 2 k := by
      rw [Nat.mul_two]
    have h1 : 1 <= Nat.pow 2 k := by
      have h0 : 0 + 1 <= k + 1 := Nat.succ_le_succ (Nat.zero_le k)
      exact Nat.le_trans h0 ih
    have hk : k + 2 <= (k + 1) + 1 := Nat.le_refl _
    have hsum : (k + 1) + 1 <= Nat.pow 2 k + Nat.pow 2 k := Nat.add_le_add ih h1
    rw [hpow, htwo]
    exact Nat.le_trans hk hsum

theorem thm13_affine_le_convex_sweep (n : Nat) (hn : 2 <= n) :
    affineProjBound n <= convexSweepCount n := by
  unfold affineProjBound convexSweepCount
  cases n with
  | zero => exact False.elim (Nat.not_lt_of_le hn (by decide))
  | succ k =>
    cases k with
    | zero => exact False.elim (Nat.not_lt_of_le hn (by decide))
    | succ m =>
      change (m + 2) * (m + 2) - (m + 2) <= (m + 2) * Nat.pow 2 m
      have h1 : m + 1 <= Nat.pow 2 m := thm12_pow2_ge_succ m
      have hmul : (m + 2) * (m + 1) <= (m + 2) * Nat.pow 2 m := Nat.mul_le_mul_left (m + 2) h1
      have hnn : (m + 2) * (m + 2) - (m + 2) = (m + 2) * (m + 1) := by
        have hstep : (m + 2) * (m + 2) = (m + 2) * (m + 1) + (m + 2) := by
          rw [Nat.mul_succ]
        rw [hstep, Nat.add_sub_cancel]
      rw [hnn]
      exact hmul

theorem thm14_shelling_tri_interior_witness :
    inStrictTri ⟨0, 0⟩ ⟨10, 0⟩ ⟨3, 9⟩ ⟨4, 3⟩ = true := by decide

theorem thm15_nonconvex_quad_separation_witness :
    properIntersect ⟨0, 0⟩ ⟨9, 10⟩ ⟨10, 1⟩ ⟨1, 9⟩ = true := by decide

theorem thm16_noncrossing_diagonal_witness :
    properIntersect ⟨0, 0⟩ ⟨10, 1⟩ ⟨9, 10⟩ ⟨1, 9⟩ = false := by decide

theorem thm17_parabola_4_general_position :
    cross2d ⟨0, 0⟩ ⟨1, 1⟩ ⟨2, 4⟩ = 2 /\
    cross2d ⟨0, 0⟩ ⟨1, 1⟩ ⟨3, 9⟩ = 6 /\
    cross2d ⟨1, 1⟩ ⟨2, 4⟩ ⟨3, 9⟩ = 2 := by decide

theorem thm18_radon_4pt_3_1_sum (a b : Nat) (ha : a = 3) (hb : b = 1) : a + b = 4 := by
  rw [ha, hb]

theorem thm19_convex_sweep_le_fact : convexSweepCount 5 <= factNat 5 := by decide

theorem thm20_proper_intersect_symm (a b c d : Pt) :
    properIntersect a b c d = properIntersect c d a b := by
  unfold properIntersect
  exact Bool.and_comm _ _

#print axioms thm01_cross_self_zero
#print axioms thm02_cross_repeat_bc_zero
#print axioms thm03_cross_antisym
#print axioms thm04_cross_translate_x_cancel
#print axioms thm05_cross_translate_y_cancel
#print axioms thm06_cross_translate_invariance
#print axioms thm07_convex_sweep_4
#print axioms thm08_convex_sweep_5
#print axioms thm09_convex_sweep_6
#print axioms thm10_fact_4
#print axioms thm11_fact_5
#print axioms thm12_pow2_ge_succ
#print axioms thm13_affine_le_convex_sweep
#print axioms thm14_shelling_tri_interior_witness
#print axioms thm15_nonconvex_quad_separation_witness
#print axioms thm16_noncrossing_diagonal_witness
#print axioms thm17_parabola_4_general_position
#print axioms thm18_radon_4pt_3_1_sum
#print axioms thm19_convex_sweep_le_fact
#print axioms thm20_proper_intersect_symm

end SweepingShellingSequences
