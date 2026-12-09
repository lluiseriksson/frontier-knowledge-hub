/-
  arXiv:2612.10892 — MIP Primal-Dual Bound Fusion, Optimality Gap & Binary McCormick Cuts
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MipBoundFusionGap

def minB (a b : Int) : Int := if _ : a <= b then a else b

def maxB (a b : Int) : Int := if _ : a <= b then b else a

def absGap (l u : Int) : Int := u - l

def fusedL (l1 l2 : Int) : Int := maxB l1 l2

def fusedU (u1 u2 : Int) : Int := minB u1 u2

def mcCut (x1 x2 : Int) : Int := x1 + x2 - 1

theorem minB_le_left (a b : Int) : minB a b <= a := by
  unfold minB
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_refl a
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total a b with
    | Or.inl hab => exact False.elim (h hab)
    | Or.inr hba => exact hba

theorem minB_le_right (a b : Int) : minB a b <= b := by
  unfold minB
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl b

theorem maxB_ge_left (a b : Int) : a <= maxB a b := by
  unfold maxB
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl a

theorem maxB_ge_right (a b : Int) : b <= maxB a b := by
  unfold maxB
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_refl b
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total a b with
    | Or.inl hab => exact False.elim (h hab)
    | Or.inr hba => exact hba

theorem le_fusedU {z u1 u2 : Int} (h1 : z <= u1) (h2 : z <= u2) : z <= fusedU u1 u2 := by
  unfold fusedU minB
  match (inferInstance : Decidable (u1 <= u2)) with
  | isTrue h => rw [dite_eq_left h]; exact h1
  | isFalse h => rw [dite_eq_right h]; exact h2

theorem fusedL_le {z l1 l2 : Int} (h1 : l1 <= z) (h2 : l2 <= z) : fusedL l1 l2 <= z := by
  unfold fusedL maxB
  match (inferInstance : Decidable (l1 <= l2)) with
  | isTrue h => rw [dite_eq_left h]; exact h2
  | isFalse h => rw [dite_eq_right h]; exact h1

theorem fused_encloses_opt {l1 l2 u1 u2 z : Int}
    (hl1 : l1 <= z) (hu1 : z <= u1) (hl2 : l2 <= z) (hu2 : z <= u2) :
    fusedL l1 l2 <= z /\ z <= fusedU u1 u2 :=
  And.intro (fusedL_le hl1 hl2) (le_fusedU hu1 hu2)

theorem fused_consistent {l1 l2 u1 u2 z : Int}
    (hl1 : l1 <= z) (hu1 : z <= u1) (hl2 : l2 <= z) (hu2 : z <= u2) :
    fusedL l1 l2 <= fusedU u1 u2 :=
  Int.le_trans (fusedL_le hl1 hl2) (le_fusedU hu1 hu2)

theorem absGap_nonneg {l u : Int} (h : l <= u) : 0 <= absGap l u :=
  Int.sub_nonneg_of_le h

theorem absGap_optimal (z : Int) : absGap z z = 0 := Int.sub_self z

theorem absGap_fused_le_first (l1 l2 u1 u2 : Int) :
    absGap (fusedL l1 l2) (fusedU u1 u2) <= absGap l1 u1 := by
  unfold absGap fusedL fusedU
  rw [@Int.sub_eq_add_neg (minB u1 u2) (maxB l1 l2), @Int.sub_eq_add_neg u1 l1]
  exact Int.add_le_add (minB_le_left u1 u2) (Int.neg_le_neg (maxB_ge_left l1 l2))

theorem absGap_fused_le_second (l1 l2 u1 u2 : Int) :
    absGap (fusedL l1 l2) (fusedU u1 u2) <= absGap l2 u2 := by
  unfold absGap fusedL fusedU
  rw [@Int.sub_eq_add_neg (minB u1 u2) (maxB l1 l2), @Int.sub_eq_add_neg u2 l2]
  exact Int.add_le_add (minB_le_right u1 u2) (Int.neg_le_neg (maxB_ge_right l1 l2))

theorem absGap_shift (l u c : Int) : absGap (l + c) (u + c) = absGap l u := by
  unfold absGap
  rw [@Int.sub_eq_add_neg (u + c) (l + c), @Int.neg_add l c]
  rw [Int.add_assoc u c (-l + -c), Int.add_comm c (-l + -c)]
  rw [Int.add_assoc (-l) (-c) c, Int.add_left_neg, Int.add_zero]
  rw [<- @Int.sub_eq_add_neg u l]

theorem fusedU_comm (u1 u2 : Int) : fusedU u1 u2 = fusedU u2 u1 :=
  Int.le_antisymm (le_fusedU (minB_le_right u1 u2) (minB_le_left u1 u2)) (le_fusedU (minB_le_right u2 u1) (minB_le_left u2 u1))

theorem fusedL_comm (l1 l2 : Int) : fusedL l1 l2 = fusedL l2 l1 :=
  Int.le_antisymm (fusedL_le (maxB_ge_right l2 l1) (maxB_ge_left l2 l1)) (fusedL_le (maxB_ge_right l1 l2) (maxB_ge_left l1 l2))

theorem mcCut_00 : mcCut 0 0 = -1 := rfl

theorem mcCut_01 : mcCut 0 1 = 0 := rfl

theorem mcCut_10 : mcCut 1 0 = 0 := rfl

theorem mcCut_11 : mcCut 1 1 = 1 := rfl

theorem mcCut_le_min {x1 x2 : Int} (h1 : x1 <= 1) (h2 : x2 <= 1) :
    mcCut x1 x2 <= minB x1 x2 := by
  unfold mcCut
  apply le_fusedU
  · rw [@Int.sub_eq_add_neg (x1 + x2) 1, Int.add_assoc x1 x2 (-1)]
    have hn2 : x2 + -1 <= 0 := by
      have ha := Int.add_le_add_right h2 (-1)
      rw [Int.add_right_neg] at ha
      exact ha
    have res := Int.add_le_add_left hn2 x1
    rw [Int.add_zero] at res
    exact res
  · rw [@Int.sub_eq_add_neg (x1 + x2) 1, Int.add_comm x1 x2, Int.add_assoc x2 x1 (-1)]
    have hn1 : x1 + -1 <= 0 := by
      have ha := Int.add_le_add_right h1 (-1)
      rw [Int.add_right_neg] at ha
      exact ha
    have res := Int.add_le_add_left hn1 x2
    rw [Int.add_zero] at res
    exact res

end MipBoundFusionGap
