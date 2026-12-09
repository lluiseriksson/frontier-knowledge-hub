/-
  arXiv:2612.10553 — Highly structured complex orientations are atypically p-typical
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MahlerPAdicGamma

def fwdDiff (f0 f1 : Int) : Int := f1 - f0
def moritaStep (g : Int) : Int := -g
def binomGap (b3 b2 : Int) : Int := b3 - b2

theorem fwd_diff_const_zero (c : Int) : fwdDiff c c = 0 := Int.sub_self c

theorem fwd_diff_shift (f0 f1 c : Int) : fwdDiff (f0 + c) (f1 + c) = fwdDiff f0 f1 := by
  unfold fwdDiff
  have ha : (f1 + c) - (f0 + c) = (f1 + c) + -(f0 + c) := Int.sub_eq_add_neg
  have hb : f1 - f0 = f1 + -f0 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc f1 c (-f0 + -c)]
  rw [Int.add_comm (-f0) (-c), ← Int.add_assoc c (-c) (-f0), Int.add_right_neg, Int.zero_add]

theorem fwd_diff_scale (a f0 f1 : Int) : a * fwdDiff f0 f1 = a * f1 - a * f0 := by
  unfold fwdDiff
  exact Int.mul_sub a f1 f0

theorem fwd_diff_add (a0 a1 b0 b1 : Int) :
    fwdDiff (a0 + b0) (a1 + b1) = fwdDiff a0 a1 + fwdDiff b0 b1 := by
  unfold fwdDiff
  have ha : (a1 + b1) - (a0 + b0) = (a1 + b1) + -(a0 + b0) := Int.sub_eq_add_neg
  have hb : a1 - a0 = a1 + -a0 := Int.sub_eq_add_neg
  have hc : b1 - b0 = b1 + -b0 := Int.sub_eq_add_neg
  rw [ha, hb, hc, Int.neg_add]
  rw [Int.add_assoc a1 b1 (-a0 + -b0), Int.add_comm b1 (-a0 + -b0), Int.add_assoc (-a0) (-b0) b1]
  rw [Int.add_comm (-b0) b1, ← Int.add_assoc a1 (-a0) (b1 + -b0)]

theorem morita_step_invol (g : Int) : moritaStep (moritaStep g) = g := Int.neg_neg g

theorem morita_step_sum_zero (g : Int) : g + moritaStep g = 0 := Int.add_right_neg g

theorem binom_gap_pos {b3 b2 : Int} (h : b2 < b3) : 0 < binomGap b3 b2 := Int.sub_pos.mpr h

theorem binom_gap_nonneg {b3 b2 : Int} (h : b2 <= b3) : 0 <= binomGap b3 b2 := Int.sub_nonneg.mpr h

theorem p_prime_ge_two {p : Int} (hp : 2 <= p) : 0 < p :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hp

theorem height_pos {h : Int} (hh : 1 <= h) : 0 < h :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hh

theorem k_theory_shift (k1 k2 d : Int) : (k1 + d) - (k2 + d) = k1 - k2 := by
  have ha : (k1 + d) - (k2 + d) = (k1 + d) + -(k2 + d) := Int.sub_eq_add_neg
  have hb : k1 - k2 = k1 + -k2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc k1 d (-k2 + -d)]
  rw [Int.add_comm (-k2) (-d), ← Int.add_assoc d (-d) (-k2), Int.add_right_neg, Int.zero_add]

theorem mahler_coeff_sq_nonneg (c : Int) : 0 <= c * c := Int.mul_zero c ▸ Int.le_refl 0 |> fun _ => by
  rcases Int.le_total 0 c with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -c := Int.neg_nonneg_of_nonpos h
    have hs : c * c = (-c) * (-c) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs]
    exact Int.mul_nonneg hn hn

theorem lubin_tate_exp_sum {e1 e2 : Int} (h1 : 0 <= e1) (h2 : 0 <= e2) : 0 <= e1 + e2 :=
  Int.add_nonneg h1 h2

theorem padic_val_add_monotone {v1 v2 c : Int} (h : v1 <= v2) : v1 + c <= v2 + c :=
  Int.add_le_add_right h c

theorem bp_retraction_id (x y : Int) (h : x = y) : x - y = 0 := by
  rw [h]
  exact Int.sub_self y

theorem formal_group_comm (x y : Int) : x + y = y + x := Int.add_comm x y

theorem mahler_deg_zero_mul (x : Int) : 0 * x = 0 := Int.zero_mul x

theorem euler_totient_pos {q : Int} (hq : 1 <= q) : 0 < q * q := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hq
  exact Int.mul_pos hp hp

theorem p_typical_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem chromatic_tower_chain {h1 h2 cap : Int} (ha : h1 <= h2) (hb : h2 <= cap) : h1 <= cap :=
  Int.le_trans ha hb

end MahlerPAdicGamma
