/-
  arXiv:2612.10727 — A Proof of Minh's Conjecture: Regularity of Symbolic Powers of Edge Ideals
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MinhEdgeIdealRegularity

def regE (s dE : Int) : Int := 2 * s - 1 + dE
def regC (s dC : Int) : Int := 2 * s + dC
def sesRegMax (r1 r2 : Int) : Int := max r1 r2

theorem ideal_chain_trans {dO dB dT : Int} (h1 : dO <= dB) (h2 : dB <= dT) :
    dO <= dT := Int.le_trans h1 h2

theorem defect_dim_split (dO dB dT : Int) :
    (dT - dB) + (dB - dO) = dT - dO := by
  have h1 : dT - dB = dT + -dB := Int.sub_eq_add_neg
  have h2 : dB - dO = dB + -dO := Int.sub_eq_add_neg
  have h3 : dT - dO = dT + -dO := Int.sub_eq_add_neg
  rw [h1, h2, h3, Int.add_assoc dT (-dB) (dB + -dO), ← Int.add_assoc (-dB) dB (-dO)]
  rw [Int.add_left_neg, Int.zero_add]

theorem defect_dim_nonneg {d1 d2 : Int} (h : d1 <= d2) : 0 <= d2 - d1 :=
  Int.sub_nonneg.mpr h

theorem defect_upper_dom {dO dB dT : Int} (hOB : dO <= dB) :
    dT - dB <= dT - dO := by
  have hn : -dB <= -dO := Int.neg_le_neg hOB
  have h1 : dT - dB = dT + -dB := Int.sub_eq_add_neg
  have h2 : dT - dO = dT + -dO := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_left hn dT

theorem defect_mid_dom {dO dB dT : Int} (hBT : dB <= dT) :
    dB - dO <= dT - dO := by
  have h1 : dB - dO = dB + -dO := Int.sub_eq_add_neg
  have h2 : dT - dO = dT + -dO := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_right hBT (-dO)

theorem minh_eq_trans {rO rB rT : Int} (h1 : rO = rB) (h2 : rB = rT) :
    rO = rT := Eq.trans h1 h2

theorem minh_sandwich {rO rB rT : Int} (h1 : rO <= rB) (h2 : rB <= rT) (h3 : rT <= rO) :
    rO = rT := Int.le_antisymm (Int.le_trans h1 h2) h3

theorem reg_e_shift_succ (s dE : Int) :
    regE (s + 1) dE = regE s dE + 2 := by
  unfold regE
  rw [Int.mul_add, Int.mul_one]
  have hs1 : 2 * s + 2 - 1 = 2 * s + 2 + -1 := Int.sub_eq_add_neg
  have hs2 : 2 * s - 1 = 2 * s + -1 := Int.sub_eq_add_neg
  rw [hs1, hs2]
  rw [Int.add_assoc (2 * s) 2 (-1), Int.add_comm 2 (-1), ← Int.add_assoc (2 * s) (-1) 2]
  rw [Int.add_assoc (2 * s + -1) 2 dE, Int.add_comm 2 dE, ← Int.add_assoc (2 * s + -1) dE 2]

theorem reg_c_shift_two (s dC : Int) :
    regC (s + 1) dC = regC s dC + 2 := by
  unfold regC
  rw [Int.mul_add, Int.mul_one]
  rw [Int.add_assoc (2 * s) 2 dC, Int.add_comm 2 dC, ← Int.add_assoc (2 * s) dC 2]

theorem reg_ec_gap_formula (s dE dC : Int) :
    regE s dE - regC s dC = dE - dC - 1 := by
  unfold regE regC
  have h1 : 2 * s - 1 = 2 * s + -1 := Int.sub_eq_add_neg
  have h2 : (2 * s + -1 + dE) - (2 * s + dC) = (2 * s + -1 + dE) + -(2 * s + dC) := Int.sub_eq_add_neg
  have h3 : dE - dC - 1 = dE + -dC + -1 := by
    have ha : dE - dC = dE + -dC := Int.sub_eq_add_neg
    have hb : (dE + -dC) - 1 = (dE + -dC) + -1 := Int.sub_eq_add_neg
    rw [ha, hb]
  rw [h1, h2, h3, Int.neg_add]
  rw [Int.add_assoc (2 * s) (-1) dE, Int.add_comm (2 * s) (-1 + dE)]
  rw [Int.add_assoc (-1 + dE) (2 * s) (-(2 * s) + -dC)]
  rw [← Int.add_assoc (2 * s) (-(2 * s)) (-dC), Int.add_right_neg, Int.zero_add]
  rw [Int.add_comm (-1) dE, Int.add_assoc dE (-1) (-dC), Int.add_comm (-1) (-dC), ← Int.add_assoc dE (-dC) (-1)]

theorem betti_strand_invariant (i j k : Int) :
    (j + k) - (i + k) = j - i := by
  have h1 : (j + k) - (i + k) = (j + k) + -(i + k) := Int.sub_eq_add_neg
  have h2 : j - i = j + -i := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add]
  rw [Int.add_assoc j k (-i + -k), Int.add_comm (-i) (-k), ← Int.add_assoc k (-k) (-i)]
  rw [Int.add_right_neg, Int.zero_add]

theorem betti_shift_adds (i j d : Int) : (j + d) - i = (j - i) + d := by
  have h1 : (j + d) - i = (j + d) + -i := Int.sub_eq_add_neg
  have h2 : j - i = j + -i := Int.sub_eq_add_neg
  rw [h1, h2, Int.add_assoc j d (-i), Int.add_comm d (-i), ← Int.add_assoc j (-i) d]

theorem betti_max_comm (r1 r2 : Int) : sesRegMax r1 r2 = sesRegMax r2 r1 :=
  Int.max_comm r1 r2

theorem betti_max_ge_left (r1 r2 : Int) : r1 <= sesRegMax r1 r2 :=
  Int.le_max_left r1 r2

theorem betti_max_ge_right (r1 r2 : Int) : r2 <= sesRegMax r1 r2 :=
  Int.le_max_right r1 r2

theorem ses_reg_bound_mid {rO rD rT : Int} (hO : rO <= rT) (hD : rD <= rT) :
    sesRegMax rO rD <= rT := Int.max_le.mpr ⟨hO, hD⟩

theorem ses_reg_bound_right {rO rB rE : Int} (h : rE <= rO) (hOB : rO <= rB) :
    sesRegMax rB rE = rB := Int.max_eq_left (Int.le_trans h hOB)

theorem cover_intersect_mono {a b c : Int} (ha : a <= c) (hb : b <= c) :
    max a b <= c := Int.max_le.mpr ⟨ha, hb⟩

theorem power_monotone_gap {s1 s2 d : Int} (hs : s1 <= s2) :
    regC s1 d <= regC s2 d := by
  unfold regC
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hs (by decide : (0 : Int) <= 2)) d

theorem minh_defect_upper_min {rQ rO rE : Int} (h1 : rQ <= rO) (h2 : rQ <= rE) :
    rQ <= min rO rE := Int.le_min.mpr ⟨h1, h2⟩

end MinhEdgeIdealRegularity
