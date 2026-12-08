/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11389
  Peng-Shuai Wang — Anchor Bottleneck Cross-Attention Complexity Dominance
  (20 theorems, Init-only).
-/

namespace PointTransformerCrossAttnBridge

def quadCost (nIn : Int) : Int := nIn * nIn

def bridgeCost (nIn nAnc depth : Int) : Int :=
  2 * (nIn * nAnc) + depth * (nAnc * nAnc)

def costSaving (nIn nAnc depth : Int) : Int :=
  quadCost nIn - bridgeCost nIn nAnc depth

theorem bridgeCost_le_linearBound {nIn nAnc depth : Int}
    (ha : 0 <= nAnc) (hd : 0 <= depth) (hle : nAnc <= nIn) :
    bridgeCost nIn nAnc depth <= (2 * nAnc + depth * nAnc) * nIn := by
  unfold bridgeCost
  rw [Int.add_mul (2 * nAnc) (depth * nAnc) nIn]
  have h1 : 2 * (nIn * nAnc) = 2 * nAnc * nIn := by
    rw [Int.mul_comm nIn nAnc, Int.mul_assoc 2 nAnc nIn]
  have h2 : depth * (nAnc * nAnc) <= depth * nAnc * nIn := by
    rw [<- Int.mul_assoc depth nAnc nAnc]
    exact Int.mul_le_mul_of_nonneg_left hle (Int.mul_nonneg hd ha)
  rw [h1]
  exact Int.add_le_add_left h2 (2 * nAnc * nIn)

theorem bridgeCost_le_quad {nIn nAnc depth : Int}
    (ha : 0 <= nAnc) (hd : 0 <= depth) (hle : nAnc <= nIn) (hcap : 2 * nAnc + depth * nAnc <= nIn) :
    bridgeCost nIn nAnc depth <= quadCost nIn := by
  have hi : 0 <= nIn := Int.le_trans ha hle
  have hb := bridgeCost_le_linearBound ha hd hle
  have hq : (2 * nAnc + depth * nAnc) * nIn <= quadCost nIn :=
    Int.mul_le_mul_of_nonneg_right hcap hi
  exact Int.le_trans hb hq

theorem costSaving_nonneg {nIn nAnc depth : Int}
    (ha : 0 <= nAnc) (hd : 0 <= depth) (hle : nAnc <= nIn) (hcap : 2 * nAnc + depth * nAnc <= nIn) :
    0 <= costSaving nIn nAnc depth :=
  Int.sub_nonneg_of_le (bridgeCost_le_quad ha hd hle hcap)

theorem quadCost_nonneg (nIn : Int) : 0 <= quadCost nIn := by
  unfold quadCost
  match Int.le_total 0 nIn with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg nIn nIn]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem bridgeCost_nonneg {nIn nAnc depth : Int} (hi : 0 <= nIn) (ha : 0 <= nAnc) (hd : 0 <= depth) :
    0 <= bridgeCost nIn nAnc depth :=
  Int.add_nonneg
    (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (Int.mul_nonneg hi ha))
    (Int.mul_nonneg hd (Int.mul_nonneg ha ha))

theorem bridgeCost_zero_anchor (nIn depth : Int) : bridgeCost nIn 0 depth = 0 := by
  unfold bridgeCost
  rw [Int.mul_zero nIn, Int.mul_zero 0, Int.mul_zero 2, Int.mul_zero depth, Int.add_zero]

theorem bridgeCost_zero_depth (nIn nAnc : Int) : bridgeCost nIn nAnc 0 = 2 * (nIn * nAnc) := by
  unfold bridgeCost
  rw [Int.zero_mul (nAnc * nAnc), Int.add_zero]

theorem bridgeCost_le_quad_eq_saving {nIn nAnc depth : Int} :
    bridgeCost nIn nAnc depth + costSaving nIn nAnc depth = quadCost nIn := by
  unfold costSaving
  rw [Int.add_comm, Int.sub_add_cancel]

theorem bridgeCost_mono_depth {nIn nAnc d1 d2 : Int} (hd : d1 <= d2) (ha : 0 <= nAnc) :
    bridgeCost nIn nAnc d1 <= bridgeCost nIn nAnc d2 := by
  unfold bridgeCost
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hd (Int.mul_nonneg ha ha)) (2 * (nIn * nAnc))

theorem bridgeCost_mono_nIn {n1 n2 nAnc depth : Int} (hn : n1 <= n2) (ha : 0 <= nAnc) :
    bridgeCost n1 nAnc depth <= bridgeCost n2 nAnc depth := by
  unfold bridgeCost
  have h1 : n1 * nAnc <= n2 * nAnc := Int.mul_le_mul_of_nonneg_right hn ha
  exact Int.add_le_add_right
    (Int.mul_le_mul_of_nonneg_left h1 (Int.le_of_lt (by decide : (0 : Int) < 2)))
    (depth * (nAnc * nAnc))

theorem bridgeCost_mono_nAnc {nIn a1 a2 depth : Int}
    (hi : 0 <= nIn) (ha0 : 0 <= a1) (ha : a1 <= a2) (hd : 0 <= depth) :
    bridgeCost nIn a1 depth <= bridgeCost nIn a2 depth := by
  unfold bridgeCost
  have h1 : 2 * (nIn * a1) <= 2 * (nIn * a2) :=
    Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul_of_nonneg_left ha hi) (Int.le_of_lt (by decide : (0 : Int) < 2))
  have h2 : depth * (a1 * a1) <= depth * (a2 * a2) :=
    Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul ha ha ha0 (Int.le_trans ha0 ha)) hd
  exact Int.add_le_add h1 h2

theorem costSaving_anti_depth {nIn nAnc d1 d2 : Int} (hd : d1 <= d2) (ha : 0 <= nAnc) :
    costSaving nIn nAnc d2 <= costSaving nIn nAnc d1 :=
  Int.sub_le_sub_left (bridgeCost_mono_depth hd ha) (quadCost nIn)

theorem costSaving_anti_nAnc {nIn a1 a2 depth : Int}
    (hi : 0 <= nIn) (ha0 : 0 <= a1) (ha : a1 <= a2) (hd : 0 <= depth) :
    costSaving nIn a2 depth <= costSaving nIn a1 depth :=
  Int.sub_le_sub_left (bridgeCost_mono_nAnc hi ha0 ha hd) (quadCost nIn)

theorem costSaving_le_quad {nIn nAnc depth : Int} (hi : 0 <= nIn) (ha : 0 <= nAnc) (hd : 0 <= depth) :
    costSaving nIn nAnc depth <= quadCost nIn :=
  Int.sub_le_self (quadCost nIn) (bridgeCost_nonneg hi ha hd)

theorem costSaving_zero_anchor (nIn depth : Int) : costSaving nIn 0 depth = quadCost nIn := by
  unfold costSaving
  rw [bridgeCost_zero_anchor, Int.sub_zero]

theorem quadCost_mono {n1 n2 : Int} (h0 : 0 <= n1) (h : n1 <= n2) : quadCost n1 <= quadCost n2 :=
  Int.mul_le_mul h h h0 (Int.le_trans h0 h)

theorem bridgeCost_add_depth (nIn nAnc d1 d2 : Int) :
    bridgeCost nIn nAnc (d1 + d2) = bridgeCost nIn nAnc d1 + d2 * (nAnc * nAnc) := by
  unfold bridgeCost
  rw [Int.add_mul d1 d2 (nAnc * nAnc), Int.add_assoc]

theorem quadCost_sample : quadCost 2048 = 4194304 := rfl

theorem bridgeCost_sample : bridgeCost 2048 64 4 = 278528 := rfl

theorem costSaving_sample : costSaving 2048 64 4 = 3915776 := rfl

end PointTransformerCrossAttnBridge
