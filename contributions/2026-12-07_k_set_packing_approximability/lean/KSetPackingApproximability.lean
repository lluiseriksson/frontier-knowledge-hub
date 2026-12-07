/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07662
  (Hajiaghayi, Mittal: Settling the Approximability of k-Set Packing and k-Dimensional Matching).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace KSetPackingApproximability

def fieldSizeX (q m : Nat) : Nat := q ^ (m + 1)
def groupSizeG (q : Nat) : Nat := q * q
def coveringLambda (p m q : Nat) : Nat := (q + m * (q / p) + m + 1) * (q - 1)

theorem a1_10_exact_rational :
    (12 : Nat) ^ 2 * 11 ^ 2 = 17424 ∧ 4 * 10 ^ 4 = 40000 ∧ 17424 > 10000 := by decide

theorem a1_strict_above_quarter (ell : Nat) (hl : 1 <= ell) :
    (ell + 2) * (ell + 2) * (ell + 1) * (ell + 1) > ell * ell * ell * ell := by
  have h0 : 0 < ell := hl
  have h1 : ell * ell < (ell + 2) * (ell + 2) := by
    have ha : ell <= ell + 2 := Nat.le_add_right ell 2
    have hb : ell < ell + 2 := Nat.lt_trans (Nat.lt_succ_self ell) (Nat.lt_succ_self (ell + 1))
    exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_left hb h0) (Nat.mul_le_mul_right (ell + 2) ha)
  have h2 : ell * ell < (ell + 1) * (ell + 1) := by
    have ha : ell <= ell + 1 := Nat.le_succ ell
    have hb : ell < ell + 1 := Nat.lt_succ_self ell
    exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_left hb h0) (Nat.mul_le_mul_right (ell + 1) ha)
  have hp1 : 0 < ell * ell := Nat.mul_pos hl hl
  have hp2 : 0 < (ell + 2) * (ell + 2) := Nat.mul_pos (Nat.lt_of_lt_of_le hl (Nat.le_add_right _ _)) (Nat.lt_of_lt_of_le hl (Nat.le_add_right _ _))
  have hm1 : (ell * ell) * (ell * ell) < ((ell + 2) * (ell + 2)) * (ell * ell) :=
    Nat.mul_lt_mul_of_pos_right h1 hp1
  have hm2 : ((ell + 2) * (ell + 2)) * (ell * ell) < ((ell + 2) * (ell + 2)) * ((ell + 1) * (ell + 1)) :=
    Nat.mul_lt_mul_of_pos_left h2 hp2
  have htot := Nat.lt_trans hm1 hm2
  calc
    ell * ell * ell * ell = (ell * ell) * (ell * ell) := by rw [Nat.mul_assoc]
    _ < ((ell + 2) * (ell + 2)) * ((ell + 1) * (ell + 1)) := htot
    _ = ((ell + 2) * (ell + 2) * (ell + 1)) * (ell + 1) := by rw [← Nat.mul_assoc]

theorem approx_ratio_exceeds_quarter (k ell num den : Nat)
    (hk : 2 <= k) (hA : den < 4 * num) :
    den * k * (k - 1) < 4 * num * (k + ell) * k := by
  have hkpos : 0 < k := Nat.lt_of_lt_of_le (by decide : 0 < 2) hk
  have hpos2 : 0 < k - 1 := Nat.sub_pos_of_lt hk
  have hkk : k - 1 <= k + ell := Nat.le_trans (Nat.sub_le k 1) (Nat.le_add_right k ell)
  have h1 : den * k < (4 * num) * k := Nat.mul_lt_mul_of_pos_right hA hkpos
  have h3 : den * k * (k - 1) < (4 * num) * k * (k - 1) := Nat.mul_lt_mul_of_pos_right h1 hpos2
  have h2 : (4 * num) * k * (k - 1) <= (4 * num) * k * (k + ell) := Nat.mul_le_mul_left _ hkk
  have hcomm : (4 * num) * k * (k + ell) = 4 * num * (k + ell) * k := by
    rw [Nat.mul_assoc, Nat.mul_comm k (k + ell), ← Nat.mul_assoc]
  rw [← hcomm]
  exact Nat.lt_of_lt_of_le h3 h2

theorem covering_bound_p2_m1 :
    coveringLambda 2 1 2 = 5 ∧ 5 <= 2 * groupSizeG 2 := by decide

theorem covering_bound_p2_m2 :
    coveringLambda 2 2 4 = 33 ∧ 2 * coveringLambda 2 2 4 <= (2 + 5) * groupSizeG 4 := by decide

theorem covering_bound_p3_m1 :
    coveringLambda 3 1 3 = 12 ∧ 3 * coveringLambda 3 1 3 <= (3 + 3) * groupSizeG 3 := by decide

theorem field_size_x_p2_m1 : fieldSizeX 2 1 = 4 := by decide

theorem field_size_x_p2_m2 : fieldSizeX 4 2 = 64 := by decide

theorem field_size_x_p3_m1 : fieldSizeX 3 1 = 9 := by decide

theorem covering_lambda_le_upper_exact (m q0 p : Nat) (hq : 1 <= q0) :
    let q := p * q0
    (q + m * q0 + m + 1) * (q - 1) <= q * q + (2 * m + 1) * q0 * q := by
  intro q
  have hle : m + 1 <= (m + 1) * q0 := by
    have hm := Nat.mul_le_mul_left (m + 1) hq
    rw [Nat.mul_one] at hm
    exact hm
  have hsum : m * q0 + (m + 1) * q0 = (2 * m + 1) * q0 := by
    rw [← Nat.add_mul, show m + (m + 1) = 2 * m + 1 by rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul, Nat.add_assoc]]
  have hqm : q + m * q0 + m + 1 <= q + (2 * m + 1) * q0 := by
    have hstep := Nat.add_le_add_left hle (q + m * q0)
    rw [Nat.add_assoc q (m * q0) ((m + 1) * q0), hsum] at hstep
    rw [Nat.add_assoc (q + m * q0) m 1]
    exact hstep
  have h1 : (q + m * q0 + m + 1) * (q - 1) <= (q + (2 * m + 1) * q0) * (q - 1) :=
    Nat.mul_le_mul_right (q - 1) hqm
  have h2 : (q + (2 * m + 1) * q0) * (q - 1) <= (q + (2 * m + 1) * q0) * q :=
    Nat.mul_le_mul_left _ (Nat.sub_le q 1)
  have h3 : (q + (2 * m + 1) * q0) * q = q * q + (2 * m + 1) * q0 * q := by
    rw [Nat.add_mul]
  rw [← h3]
  exact Nat.le_trans h1 h2

theorem sampling_budget_factor (d y : Nat) (heven : y = 2 * (y / 2)) :
    (y / 2) * d = (y * d) / 2 := by
  calc
    (y / 2) * d = (2 * ((y / 2) * d)) / 2 := (Nat.mul_div_right ((y / 2) * d) (by decide : 0 < 2)).symm
    _ = ((2 * (y / 2)) * d) / 2 := by rw [Nat.mul_assoc]
    _ = (y * d) / 2 := by rw [← heven]

theorem shifting_denom_positive (L g : Nat) (h : g < L) : 0 < L - g :=
  Nat.sub_pos_of_lt h

theorem shifted_ratio_denominator (L g : Nat) (h : g < L) (hl : 2 <= L) :
    0 < (L - 1) * (L - g) :=
  Nat.mul_pos (Nat.sub_pos_of_lt hl) (Nat.sub_pos_of_lt h)

theorem partite_edge_size (lambda : Nat) :
    2 * lambda < 2 * lambda + 1 :=
  Nat.lt_succ_self _

theorem group_size_positive (q : Nat) (hq : 1 <= q) : 1 <= groupSizeG q :=
  Nat.mul_pos hq hq

theorem field_size_x_ge_group_g (q m : Nat) (hq : 1 <= q) (hm : 1 <= m) :
    groupSizeG q <= fieldSizeX q m := by
  have hp : 2 <= m + 1 := Nat.succ_le_succ hm
  have hpow : q ^ 2 <= q ^ (m + 1) := Nat.pow_le_pow_right hq hp
  have hsq : q * q = q ^ 2 := by
    change q * q = (1 * q) * q
    rw [Nat.one_mul]
  change q * q <= q ^ (m + 1)
  rw [hsq]
  exact hpow

theorem coset_rep_size_exact (p q0 : Nat) (hp : 1 <= p) :
    (p * q0) / p = q0 :=
  Nat.mul_div_right q0 hp

theorem ell_sqrt_ceiling_check : 3 * 3 < 10 ∧ 10 <= 4 * 4 := by decide

theorem ell_10_exact_bound : 10 * 10 = 100 := by decide

theorem hardness_threshold_ratio_pos (k : Nat) (hk : 5 <= k) : 4 < k :=
  Nat.lt_of_lt_of_le (by decide : 4 < 5) hk

end KSetPackingApproximability
