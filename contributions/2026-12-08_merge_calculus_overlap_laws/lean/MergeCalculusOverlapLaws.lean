/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11518
  Zhang et al. — Unified Merge Calculus for Neural Computation Graphs
  (20 theorems, Init-only).
-/

namespace MergeCalculusOverlapLaws

def convexNum (w1 w2 j1 j2 : Int) : Int := w1 * j1 + w2 * j2

def stepRec (g w1 w2 j1 j2 eps : Int) : Int := g * convexNum w1 w2 j1 j2 + eps

def pathWt (lam gam : Int) : Int := lam * gam

theorem convexNum_uniform (w1 w2 j : Int) (hw : w1 + w2 = 1) :
    convexNum w1 w2 j j = j := by
  unfold convexNum
  rw [<- Int.add_mul w1 w2 j, hw, Int.one_mul]

theorem convexNum_symm (w1 w2 j1 j2 : Int) :
    convexNum w1 w2 j1 j2 = convexNum w2 w1 j2 j1 := by
  unfold convexNum
  exact Int.add_comm (w1 * j1) (w2 * j2)

theorem convexNum_left_one (j1 j2 : Int) : convexNum 1 0 j1 j2 = j1 := by
  unfold convexNum
  rw [Int.one_mul, Int.zero_mul, Int.add_zero]

theorem convexNum_right_one (j1 j2 : Int) : convexNum 0 1 j1 j2 = j2 := by
  unfold convexNum
  rw [Int.zero_mul, Int.one_mul, Int.zero_add]

theorem convexNum_lower {w1 w2 j1 j2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hws : w1 + w2 = 1) (hj : j1 <= j2) :
    j1 <= convexNum w1 w2 j1 j2 := by
  unfold convexNum
  have h1 : w2 * j1 <= w2 * j2 := Int.mul_le_mul_of_nonneg_left hj hw2
  have h2 : w1 * j1 + w2 * j1 <= w1 * j1 + w2 * j2 := Int.add_le_add_left h1 (w1 * j1)
  rw [<- Int.add_mul w1 w2 j1, hws, Int.one_mul] at h2
  have _ := hw1
  exact h2

theorem convexNum_upper {w1 w2 j1 j2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hws : w1 + w2 = 1) (hj : j1 <= j2) :
    convexNum w1 w2 j1 j2 <= j2 := by
  unfold convexNum
  have h1 : w1 * j1 <= w1 * j2 := Int.mul_le_mul_of_nonneg_left hj hw1
  have h2 : w1 * j1 + w2 * j2 <= w1 * j2 + w2 * j2 := Int.add_le_add_right h1 (w2 * j2)
  rw [<- Int.add_mul w1 w2 j2, hws, Int.one_mul] at h2
  have _ := hw2
  exact h2

theorem convexNum_nonneg {w1 w2 j1 j2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hj1 : 0 <= j1) (hj2 : 0 <= j2) :
    0 <= convexNum w1 w2 j1 j2 :=
  Int.add_nonneg (Int.mul_nonneg hw1 hj1) (Int.mul_nonneg hw2 hj2)

theorem stepRec_uniform (g w1 w2 j eps : Int) (hw : w1 + w2 = 1) :
    stepRec g w1 w2 j j eps = g * j + eps := by
  unfold stepRec
  rw [convexNum_uniform w1 w2 j hw]

theorem stepRec_zero_g (w1 w2 j1 j2 eps : Int) :
    stepRec 0 w1 w2 j1 j2 eps = eps := by
  unfold stepRec
  rw [Int.zero_mul, Int.zero_add]

theorem stepRec_zero_eps (g w1 w2 j1 j2 : Int) :
    stepRec g w1 w2 j1 j2 0 = g * convexNum w1 w2 j1 j2 :=
  Int.add_zero _

theorem stepRec_nonneg {g w1 w2 j1 j2 eps : Int}
    (hg : 0 <= g) (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hj1 : 0 <= j1) (hj2 : 0 <= j2) (he : 0 <= eps) :
    0 <= stepRec g w1 w2 j1 j2 eps :=
  Int.add_nonneg (Int.mul_nonneg hg (convexNum_nonneg hw1 hw2 hj1 hj2)) he

theorem stepRec_mono_eps {g w1 w2 j1 j2 e1 e2 : Int} (he : e1 <= e2) :
    stepRec g w1 w2 j1 j2 e1 <= stepRec g w1 w2 j1 j2 e2 :=
  Int.add_le_add_left he _

theorem stepRec_mono_j1 {g w1 w2 a b j2 eps : Int}
    (hg : 0 <= g) (hw1 : 0 <= w1) (h : a <= b) :
    stepRec g w1 w2 a j2 eps <= stepRec g w1 w2 b j2 eps := by
  unfold stepRec convexNum
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h hw1) (w2 * j2)) hg) eps

theorem stepRec_mono_g {g1 g2 w1 w2 j1 j2 eps : Int}
    (hg : g1 <= g2) (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hj1 : 0 <= j1) (hj2 : 0 <= j2) :
    stepRec g1 w1 w2 j1 j2 eps <= stepRec g2 w1 w2 j1 j2 eps :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hg (convexNum_nonneg hw1 hw2 hj1 hj2)) eps

theorem pathWt_mul_concat (l1 g1 l2 g2 : Int) :
    pathWt (l1 * l2) (g1 * g2) = pathWt l1 g1 * pathWt l2 g2 := by
  unfold pathWt
  rw [Int.mul_assoc l1 l2 (g1 * g2), <- Int.mul_assoc l2 g1 g2, Int.mul_comm l2 g1]
  rw [Int.mul_assoc g1 l2 g2, <- Int.mul_assoc l1 g1 (l2 * g2)]

theorem pathWt_nonneg {lam gam : Int} (hl : 0 <= lam) (hg : 0 <= gam) :
    0 <= pathWt lam gam :=
  Int.mul_nonneg hl hg

theorem pathWt_one_left (gam : Int) : pathWt 1 gam = gam := Int.one_mul gam

theorem pathWt_sample : pathWt 3 4 = 12 := rfl

theorem convexNum_sample : convexNum 2 3 5 7 = 31 := rfl

theorem stepRec_sample : stepRec 2 1 0 5 9 3 = 13 := rfl

end MergeCalculusOverlapLaws
