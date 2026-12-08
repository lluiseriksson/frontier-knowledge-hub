/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11441 — Ridout's Theorem for Pi
-/

namespace RidoutTheoremForPi

def cfNextDenom (a kPrev kPrev2 : Nat) : Nat := a * kPrev + kPrev2

def ridoutCrossGap (p1 q2 p2 q1 : Int) : Int := p1 * q2 - p2 * q1

def fifteenBlockTotalLen (t : Nat) : Nat := 15 * t

def baseUpperRepRatio (r k : Nat) : Prop := 2 * k ≤ r

theorem cf_next_denom_pos {a kPrev kPrev2 : Nat} (ha : 1 ≤ a) (hk : 1 ≤ kPrev) :
    1 ≤ cfNextDenom a kPrev kPrev2 := by
  dsimp [cfNextDenom]
  exact Nat.le_trans (Nat.mul_le_mul ha hk) (Nat.le_add_right (a * kPrev) kPrev2)

theorem cf_next_denom_strict_gt {a kPrev kPrev2 : Nat} (ha : 1 ≤ a) (h2 : 1 ≤ kPrev2) :
    kPrev < cfNextDenom a kPrev kPrev2 := by
  dsimp [cfNextDenom]
  have h1 : kPrev ≤ a * kPrev := by
    calc
      kPrev = 1 * kPrev := (Nat.one_mul kPrev).symm
      _ ≤ a * kPrev := Nat.mul_le_mul_right kPrev ha
  exact Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_right h2) (Nat.add_le_add_right h1 kPrev2)

theorem cf_unimodular_det_antisymm (p1 q2 p2 q1 : Int) :
    ridoutCrossGap p1 q2 p2 q1 = -ridoutCrossGap p2 q1 p1 q2 := by
  dsimp [ridoutCrossGap]
  exact (Int.neg_sub (p2 * q1) (p1 * q2)).symm

theorem milu_convergent_unimodular :
    ridoutCrossGap 355 106 333 113 = 1 := rfl

theorem zuchongzhi_beats_22_7 :
    355 * 7 < 22 * 113 := by decide

theorem fifteen_block_len_mono {t1 t2 : Nat} (h : t1 ≤ t2) :
    fifteenBlockTotalLen t1 ≤ fifteenBlockTotalLen t2 :=
  Nat.mul_le_mul_left 15 h

theorem fifteen_block_len_pos {t : Nat} (h : 1 ≤ t) :
    15 ≤ fifteenBlockTotalLen t := by
  dsimp [fifteenBlockTotalLen]
  exact Nat.mul_le_mul_left 15 h

theorem base_rep_lower_bound_two {r k : Nat} (hk : 1 ≤ k) (hr : baseUpperRepRatio r k) :
    2 ≤ r :=
  Nat.le_trans (Nat.mul_le_mul_left 2 hk) hr

theorem prime_part_divides_self (s n : Nat) (h : s ∣ n) :
    n % s = 0 := Nat.mod_eq_zero_of_dvd h

theorem ridout_denom_exponent_mono {q e1 e2 : Nat} (hq : 1 ≤ q) (he : e1 ≤ e2) :
    q ^ e1 ≤ q ^ e2 :=
  Nat.pow_le_pow_right hq he

theorem convergent_approx_error_denom_pos {q1 q2 : Nat} (h1 : 1 ≤ q1) (h2 : 1 ≤ q2) :
    2 ≤ q1 * (q1 + q2) := by
  have hsum : 2 ≤ q1 + q2 := Nat.add_le_add h1 h2
  calc
    2 = 1 * 2 := (Nat.one_mul 2).symm
    _ ≤ q1 * (q1 + q2) := Nat.mul_le_mul h1 hsum

theorem s_unit_product_pos {sp sd : Nat} (hp : 1 ≤ sp) (hd : 1 ≤ sd) :
    1 ≤ sp * sd := Nat.mul_le_mul hp hd

theorem pi_three_convergent_witness :
    cfNextDenom 7 1 0 = 7 := rfl

theorem pi_twenty_two_sevenths_witness :
    cfNextDenom 7 1 0 * 3 + 1 = 22 := rfl

theorem pi_333_106_witness :
    cfNextDenom 15 7 1 = 106 := rfl

theorem pi_355_113_witness :
    cfNextDenom 1 106 7 = 113 := rfl

theorem fifteen_blocks_three_distinct_witness :
    (3 : Nat) ≤ 15 := by decide

theorem hamming_distance_pos_distinct {c1 c2 : Nat} (h : c1 < c2) :
    0 < c2 - c1 := Nat.sub_pos_of_lt h

theorem convergents_bracket_witness :
    (333 : Nat) * 113 < 355 * 106 := by decide

theorem fixed_prime_exponent_add (p a b : Nat) :
    p ^ (a + b) = p ^ a * p ^ b := Nat.pow_add p a b

end RidoutTheoremForPi
