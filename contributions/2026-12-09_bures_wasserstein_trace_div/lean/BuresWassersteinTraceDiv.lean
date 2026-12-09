/-
  arXiv:2612.10856 — Bures-Wasserstein & Transport Trace Divergence Identities
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BuresWassersteinTraceDiv

def bwSq (trA trB fid : Int) : Int := trA + trB - 2 * fid

def frobDiffSq (dx1 dx2 : Int) : Int := dx1 * dx1 + dx2 * dx2

def transportCost (a d : Int) : Int := a * ((d - 1) * (d - 1))

def fidProd2 (a1 a2 b1 b2 : Int) : Int := a1 * b1 + a2 * b2

theorem bw_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem transportCost_nonneg {a : Int} (ha : 0 <= a) (d : Int) : 0 <= transportCost a d :=
  Int.mul_nonneg ha (bw_sq_nonneg (d - 1))

theorem transportCost_unit (a : Int) : transportCost a 1 = 0 := by
  unfold transportCost
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem transportCost_zero_mat (d : Int) : transportCost 0 d = 0 := by
  unfold transportCost
  rw [Int.zero_mul]

theorem transportCost_mono_a {a1 a2 : Int} (ha : a1 <= a2) (d : Int) :
    transportCost a1 d <= transportCost a2 d :=
  Int.mul_le_mul_of_nonneg_right ha (bw_sq_nonneg (d - 1))

theorem transportCost_scale_a (k a d : Int) :
    transportCost (k * a) d = k * transportCost a d :=
  Int.mul_assoc k a ((d - 1) * (d - 1))

theorem bwSq_symm (trA trB fid : Int) : bwSq trA trB fid = bwSq trB trA fid := by
  unfold bwSq
  rw [Int.add_comm trA trB]

theorem bwSq_diag_eq_fid (trA : Int) : bwSq trA trA trA = 0 := by
  unfold bwSq
  rw [<- Int.two_mul trA, Int.sub_self]

theorem bwSq_nonneg_of_fid_le {trA trB fid : Int} (h : 2 * fid <= trA + trB) :
    0 <= bwSq trA trB fid :=
  Int.sub_nonneg_of_le h

theorem bwSq_anti_fid {trA trB f1 f2 : Int} (hf : f1 <= f2) :
    bwSq trA trB f2 <= bwSq trA trB f1 := by
  unfold bwSq
  rw [@Int.sub_eq_add_neg (trA + trB) (2 * f2), @Int.sub_eq_add_neg (trA + trB) (2 * f1)]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_left hf (by decide : (0 : Int) <= 2))) (trA + trB)

theorem bwSq_mono_tr {a1 a2 b1 b2 fid : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    bwSq a1 b1 fid <= bwSq a2 b2 fid :=
  Int.sub_le_sub_right (Int.add_le_add ha hb) (2 * fid)

theorem frobDiffSq_nonneg (dx1 dx2 : Int) : 0 <= frobDiffSq dx1 dx2 :=
  Int.add_nonneg (bw_sq_nonneg dx1) (bw_sq_nonneg dx2)

theorem frobDiffSq_eq_bw_diag (x1 x2 y1 y2 : Int) :
    frobDiffSq (x1 - y1) (x2 - y2) =
    bwSq (x1 * x1 + x2 * x2) (y1 * y1 + y2 * y2) (x1 * y1 + x2 * y2) := by
  unfold frobDiffSq bwSq
  have h1d : forall x y : Int, (x - y) * (x - y) = (x * x + y * y) - 2 * (x * y) := by
    intro x y
    rw [Int.sub_mul x y (x - y), Int.mul_sub x x y, Int.mul_sub y x y, Int.mul_comm y x]
    rw [@Int.sub_eq_add_neg (x * x) (x * y), @Int.sub_eq_add_neg (x * y) (y * y)]
    rw [@Int.sub_eq_add_neg (x * x + -(x * y)) (x * y + -(y * y)), @Int.neg_add (x * y) (-(y * y)), Int.neg_neg]
    rw [Int.add_assoc (x * x) (-(x * y)) (-(x * y) + y * y)]
    rw [<- Int.add_assoc (-(x * y)) (-(x * y)) (y * y)]
    rw [Int.add_comm (-(x * y) + -(x * y)) (y * y)]
    rw [<- Int.add_assoc (x * x) (y * y) (-(x * y) + -(x * y))]
    rw [<- @Int.neg_add (x * y) (x * y), <- Int.two_mul (x * y)]
    rw [<- @Int.sub_eq_add_neg (x * x + y * y) (2 * (x * y))]
  have sub_sum : forall a b c d : Int, (a - b) + (c - d) = (a + c) - (b + d) := by
    intro a b c d
    rw [@Int.sub_eq_add_neg a b, @Int.sub_eq_add_neg c d, @Int.sub_eq_add_neg (a + c) (b + d), @Int.neg_add b d]
    rw [Int.add_assoc a (-b) (c + -d), Int.add_comm (-b) (c + -d), Int.add_assoc c (-d) (-b)]
    rw [Int.add_comm (-d) (-b), <- Int.add_assoc a c (-b + -d)]
  rw [h1d x1 y1, h1d x2 y2, sub_sum, <- Int.mul_add 2 (x1 * y1) (x2 * y2)]
  rw [Int.add_assoc (x1 * x1) (y1 * y1) (x2 * x2 + y2 * y2)]
  rw [Int.add_comm (y1 * y1) (x2 * x2 + y2 * y2), Int.add_assoc (x2 * x2) (y2 * y2) (y1 * y1)]
  rw [Int.add_comm (y2 * y2) (y1 * y1), <- Int.add_assoc (x1 * x1) (x2 * x2) (y1 * y1 + y2 * y2)]

theorem fid_am_gm_diag (a1 a2 b1 b2 : Int) :
    2 * fidProd2 a1 a2 b1 b2 <= (a1 * a1 + a2 * a2) + (b1 * b1 + b2 * b2) := by
  apply Int.le_of_sub_nonneg
  change 0 <= bwSq (a1 * a1 + a2 * a2) (b1 * b1 + b2 * b2) (a1 * b1 + a2 * b2)
  rw [<- frobDiffSq_eq_bw_diag a1 a2 b1 b2]
  exact frobDiffSq_nonneg (a1 - b1) (a2 - b2)

theorem frobDiffSq_symm (x1 x2 y1 y2 : Int) :
    frobDiffSq (x1 - y1) (x2 - y2) = frobDiffSq (y1 - x1) (y2 - x2) := by
  unfold frobDiffSq
  have hn : forall u v : Int, u - v = -(v - u) := by
    intro u v
    rw [@Int.sub_eq_add_neg u v, @Int.sub_eq_add_neg v u, @Int.neg_add v (-u), Int.neg_neg, Int.add_comm (-v) u]
  rw [hn x1 y1, hn x2 y2, Int.neg_mul_neg, Int.neg_mul_neg]

theorem frobDiffSq_scale (k d1 d2 : Int) :
    frobDiffSq (k * d1) (k * d2) = k * k * frobDiffSq d1 d2 := by
  unfold frobDiffSq
  have hf : forall x : Int, (k * x) * (k * x) = k * k * (x * x) := by
    intro x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  rw [hf d1, hf d2, <- Int.mul_add (k * k) (d1 * d1) (d2 * d2)]

theorem fidProd2_comm (a1 a2 b1 b2 : Int) :
    fidProd2 a1 a2 b1 b2 = fidProd2 b1 b2 a1 a2 := by
  unfold fidProd2
  rw [Int.mul_comm a1 b1, Int.mul_comm a2 b2]

theorem fidProd2_zero_right (a1 a2 : Int) : fidProd2 a1 a2 0 0 = 0 := by
  unfold fidProd2
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem fidProd2_neg_left (a1 a2 b1 b2 : Int) :
    fidProd2 (-a1) (-a2) b1 b2 = -fidProd2 a1 a2 b1 b2 := by
  unfold fidProd2
  rw [Int.neg_mul, Int.neg_mul, <- @Int.neg_add (a1 * b1) (a2 * b2)]

theorem bwSq_scale (k trA trB fid : Int) :
    bwSq (k * trA) (k * trB) (k * fid) = k * bwSq trA trB fid := by
  unfold bwSq
  rw [<- Int.mul_add k trA trB, <- Int.mul_assoc 2 k fid, Int.mul_comm 2 k, Int.mul_assoc k 2 fid]
  rw [<- Int.mul_sub k (trA + trB) (2 * fid)]

end BuresWassersteinTraceDiv
