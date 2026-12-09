/-
  arXiv:2612.10485 — MolREA: Reaction-Effect Augmented Molecular Representation Learning
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MolreaMaskedReactionAttn

def maskedWeight (m w : Int) : Int := m * w
def propDelta (yp yr : Int) : Int := yp - yr
def totalActive (kRest kLast : Int) : Int := kRest + kLast

theorem padded_position_zero (w : Int) : maskedWeight 0 w = 0 := by
  unfold maskedWeight
  exact Int.zero_mul w

theorem active_position_identity (w : Int) : maskedWeight 1 w = w := by
  unfold maskedWeight
  exact Int.one_mul w

theorem reaction_delta_antisymm (yp yr : Int) : propDelta yp yr + propDelta yr yp = 0 := by
  unfold propDelta
  have s1 : yp - yr = yp + -yr := Int.sub_eq_add_neg
  have s2 : yr - yp = yr + -yp := Int.sub_eq_add_neg
  rw [s1, s2, Int.add_assoc yp (-yr) (yr + -yp)]
  rw [← Int.add_assoc (-yr) yr (-yp), Int.add_left_neg, Int.zero_add]
  exact Int.add_right_neg yp

theorem reaction_delta_telescoping (yr ym yp : Int) :
    propDelta ym yr + propDelta yp ym = propDelta yp yr := by
  unfold propDelta
  have s1 : ym - yr = ym + -yr := Int.sub_eq_add_neg
  have s2 : yp - ym = yp + -ym := Int.sub_eq_add_neg
  have s3 : yp - yr = yp + -yr := Int.sub_eq_add_neg
  rw [s1, s2, s3, Int.add_comm (ym + -yr) (yp + -ym)]
  rw [Int.add_assoc yp (-ym) (ym + -yr), ← Int.add_assoc (-ym) ym (-yr), Int.add_left_neg, Int.zero_add]

theorem zero_delta_self (y : Int) : propDelta y y = 0 := Int.sub_self y

theorem mask_weight_nonneg {m w : Int} (hm : 0 <= m) (hw : 0 <= w) :
    0 <= maskedWeight m w := Int.mul_nonneg hm hw

theorem property_count_eight_pos : 0 < (8 : Int) := by decide

theorem conformer_count_pos {t : Int} (ht : 1 <= t) : 0 < t :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht

theorem feature_shift_invar (f1 f2 b : Int) : (f1 + b) - (f2 + b) = f1 - f2 := by
  have ha : (f1 + b) - (f2 + b) = (f1 + b) + -(f2 + b) := Int.sub_eq_add_neg
  have hb : f1 - f2 = f1 + -f2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc f1 b (-f2 + -b)]
  rw [Int.add_comm (-f2) (-b), ← Int.add_assoc b (-b) (-f2), Int.add_right_neg, Int.zero_add]

theorem active_count_comm (a b : Int) : totalActive a b = totalActive b a := Int.add_comm a b

theorem reactant_partition_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem attention_score_monotone {a1 a2 s : Int} (ha : a1 <= a2) (hs : 0 <= s) :
    a1 * s <= a2 * s := Int.mul_le_mul_of_nonneg_right ha hs

theorem reaction_sq_loss_even (e : Int) : (-e) * (-e) = e * e := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem hidden_dim_sq_pos {h : Int} (hh : 1 <= h) : 0 < h * h := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hh
  exact Int.mul_pos hp hp

theorem step_reactant_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem molecular_graph_gap {g1 g2 : Int} (h : g1 <= g2) : 0 <= g2 - g1 := Int.sub_nonneg.mpr h

theorem bond_weight_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem activation_add_pos {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem residual_cancel_zero (r : Int) : r + -r = 0 := Int.add_right_neg r

theorem molrea_pipeline_chain {e1 e2 cap : Int} (h1 : e1 <= e2) (h2 : e2 <= cap) :
    e1 <= cap := Int.le_trans h1 h2

end MolreaMaskedReactionAttn
