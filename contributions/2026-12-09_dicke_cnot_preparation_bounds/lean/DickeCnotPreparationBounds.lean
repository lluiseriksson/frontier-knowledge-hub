/-
  arXiv:2612.10810 — Dicke State CNOT Lower Bounds & Tensor Slice Rank-1 Determinant
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DickeCnotPreparationBounds

def connLb (n : Int) : Int := n - 1

def dickeGap14 (c n : Int) : Int := 14 * c - (15 * n - 3)

def tightAboveConn (n : Int) : Int := (15 * n - 3) - 14 * (n - 1)

def sliceDet (a0 b1 a1 b0 : Int) : Int := a0 * b1 - a1 * b0

theorem connLb_nonneg {n : Int} (hn : 1 <= n) : 0 <= connLb n := Int.sub_nonneg_of_le hn

theorem connLb_pos {n : Int} (hn : 2 <= n) : 0 < connLb n :=
  Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (1 : Int) < 2) hn)

theorem connLb_mono {n1 n2 : Int} (h : n1 <= n2) : connLb n1 <= connLb n2 :=
  Int.sub_le_sub_right h 1

theorem connLb_unit : connLb 1 = 0 := rfl

theorem connLb_three : connLb 3 = 2 := rfl

theorem tightAboveConn_eq (n : Int) : tightAboveConn n = n + 11 := by
  unfold tightAboveConn
  rw [Int.mul_sub 14 n 1, Int.mul_one]
  rw [@Int.sub_eq_add_neg (15 * n) 3, @Int.sub_eq_add_neg (14 * n) 14]
  rw [@Int.sub_eq_add_neg (15 * n + -3) (14 * n + -14), @Int.neg_add (14 * n) (-14), Int.neg_neg]
  rw [Int.add_assoc (15 * n) (-3) (-(14 * n) + 14), Int.add_comm (-3) (-(14 * n) + 14)]
  rw [Int.add_assoc (-(14 * n)) 14 (-3), Int.add_comm (-(14 * n)) (14 + -3)]
  rw [Int.add_comm (14 + -3) (-(14 * n)), <- Int.add_assoc (15 * n) (-(14 * n)) (14 + -3)]
  have h15 : 15 * n + -(14 * n) = n := by
    rw [<- @Int.sub_eq_add_neg (15 * n) (14 * n), <- Int.sub_mul 15 14 n]
    have h1 : (15 : Int) - 14 = 1 := rfl
    rw [h1, Int.one_mul]
  have h11 : (14 : Int) + -3 = 11 := rfl
  rw [h15, h11]

theorem tightAboveConn_pos {n : Int} (hn : 0 <= n) : 0 < tightAboveConn n := by
  rw [tightAboveConn_eq]
  have h := Int.add_le_add_right hn 11
  rw [Int.zero_add] at h
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 11) h

theorem dickeGap14_nonneg_of_bound {c n : Int} (h : 15 * n - 3 <= 14 * c) :
    0 <= dickeGap14 c n := Int.sub_nonneg_of_le h

theorem dickeGap14_mono_c {c1 c2 n : Int} (hc : c1 <= c2) :
    dickeGap14 c1 n <= dickeGap14 c2 n :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hc (by decide : (0 : Int) <= 14)) (15 * n - 3)

theorem dickeGap14_anti_n {c n1 n2 : Int} (hn : n1 <= n2) :
    dickeGap14 c n2 <= dickeGap14 c n1 := by
  unfold dickeGap14
  have h15 : 15 * n1 - 3 <= 15 * n2 - 3 :=
    Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hn (by decide : (0 : Int) <= 15)) 3
  rw [@Int.sub_eq_add_neg (14 * c) (15 * n2 - 3), @Int.sub_eq_add_neg (14 * c) (15 * n1 - 3)]
  exact Int.add_le_add_left (Int.neg_le_neg h15) (14 * c)

theorem dickeGap14_beats_conn {c n : Int} (h : 0 <= dickeGap14 c n) (hn : 0 <= n) :
    14 * connLb n < 14 * c := by
  have ht := tightAboveConn_pos hn
  unfold tightAboveConn at ht
  unfold dickeGap14 at h
  have h1 : 14 * (n - 1) < 15 * n - 3 := Int.sub_pos.mp ht
  exact Int.lt_of_lt_of_le h1 (Int.le_of_sub_nonneg h)

theorem sliceDet_product (a0 a1 b0 b1 : Int) :
    sliceDet (a0 * b0) (a1 * b1) (a1 * b0) (a0 * b1) = 0 := by
  unfold sliceDet
  have h : (a0 * b0) * (a1 * b1) = (a1 * b0) * (a0 * b1) := by
    rw [Int.mul_assoc a0 b0 (a1 * b1), Int.mul_comm b0 (a1 * b1), Int.mul_assoc a1 b1 b0]
    rw [Int.mul_comm b1 b0, <- Int.mul_assoc a1 b0 b1]
    rw [<- Int.mul_assoc a0 (a1 * b0) b1, Int.mul_comm a0 (a1 * b0)]
    rw [Int.mul_assoc (a1 * b0) a0 b1]
  rw [h]
  exact Int.sub_self ((a1 * b0) * (a0 * b1))

theorem sliceDet_zero_row (a1 b0 : Int) : sliceDet 0 0 a1 b0 = -(a1 * b0) := by
  unfold sliceDet
  rw [Int.zero_mul, Int.zero_sub]

theorem sliceDet_skew (a0 b1 a1 b0 : Int) : sliceDet a1 b0 a0 b1 = -sliceDet a0 b1 a1 b0 := by
  unfold sliceDet
  rw [Int.mul_comm a1 b0, Int.mul_comm a0 b1]
  rw [@Int.sub_eq_add_neg (b0 * a1) (b1 * a0), @Int.sub_eq_add_neg (b1 * a0) (b0 * a1)]
  rw [@Int.neg_add (b1 * a0) (-(b0 * a1)), Int.neg_neg, Int.add_comm (-(b1 * a0)) (b0 * a1)]

theorem sliceDet_scale_left (k a0 b1 a1 b0 : Int) :
    sliceDet (k * a0) b1 (k * a1) b0 = k * sliceDet a0 b1 a1 b0 := by
  unfold sliceDet
  rw [Int.mul_assoc k a0 b1, Int.mul_assoc k a1 b0, <- Int.mul_sub k (a0 * b1) (a1 * b0)]

theorem sliceDet_scale_right (k a0 b1 a1 b0 : Int) :
    sliceDet a0 (k * b1) a1 (k * b0) = k * sliceDet a0 b1 a1 b0 := by
  unfold sliceDet
  rw [<- Int.mul_assoc a0 k b1, Int.mul_comm a0 k, Int.mul_assoc k a0 b1]
  rw [<- Int.mul_assoc a1 k b0, Int.mul_comm a1 k, Int.mul_assoc k a1 b0]
  rw [<- Int.mul_sub k (a0 * b1) (a1 * b0)]

theorem gramTrace2_nonneg (x y : Int) : 0 <= x * x + y * y := by
  have sq : forall z : Int, 0 <= z * z := by
    intro z
    match Int.le_total 0 z with
    | Or.inl hz => exact Int.mul_nonneg hz hz
    | Or.inr hz =>
      have hnx : 0 <= -z := Int.neg_nonneg_of_nonpos hz
      have hm := Int.mul_nonneg hnx hnx
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg (sq x) (sq y)

theorem dicke3_exact : 15 * 3 - 3 = 14 * 3 := rfl

theorem conn_lt_n (n : Int) : connLb n < n := by
  unfold connLb
  have h := Int.add_lt_add_left (by decide : (0 : Int) < 1) (n - 1)
  rw [Int.add_zero, Int.sub_add_cancel] at h
  exact h

theorem connLb_add (a b : Int) : connLb (a + b) = connLb a + b := by
  unfold connLb
  rw [@Int.sub_eq_add_neg (a + b) 1, @Int.sub_eq_add_neg a 1, Int.add_assoc a b (-1), Int.add_comm b (-1), <- Int.add_assoc a (-1) b]

end DickeCnotPreparationBounds
