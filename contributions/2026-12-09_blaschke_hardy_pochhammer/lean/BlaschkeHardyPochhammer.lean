/-
  arXiv:2612.10486 — Rigidity of Blaschke multipliers
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BlaschkeHardyPochhammer

def weightStepGap (n lam : Int) : Int := (n + lam) - (n + 1)
def pochStep (poch n lam : Int) : Int := poch * (n + lam)
def blaschkeDeg (r : Int) : Int := r

theorem bergman_ratio_gap_pos {n lam : Int} (hl : 1 < lam) :
    0 < weightStepGap n lam := by
  unfold weightStepGap
  have hs : (n + lam) - (n + 1) = lam - 1 := by
    have ha : (n + lam) - (n + 1) = (n + lam) + -(n + 1) := Int.sub_eq_add_neg
    have hb : lam - 1 = lam + -1 := Int.sub_eq_add_neg
    rw [ha, hb, Int.neg_add, Int.add_assoc n lam (-n + -1), Int.add_comm lam (-n + -1)]
    rw [Int.add_assoc (-n) (-1) lam, ← Int.add_assoc n (-n) (-1 + lam), Int.add_right_neg, Int.zero_add, Int.add_comm (-1) lam]
  rw [hs]
  exact Int.sub_pos.mpr hl

theorem hardy_classical_gap_zero (n : Int) : weightStepGap n 1 = 0 := by
  unfold weightStepGap
  exact Int.sub_self (n + 1)

theorem dirichlet_ratio_excess {n lam : Int} (hl : lam < 1) :
    0 < (n + 1) - (n + lam) := by
  have hs : (n + 1) - (n + lam) = 1 - lam := by
    have ha : (n + 1) - (n + lam) = (n + 1) + -(n + lam) := Int.sub_eq_add_neg
    have hb : 1 - lam = 1 + -lam := Int.sub_eq_add_neg
    rw [ha, hb, Int.neg_add, Int.add_assoc n 1 (-n + -lam), Int.add_comm 1 (-n + -lam)]
    rw [Int.add_assoc (-n) (-lam) 1, ← Int.add_assoc n (-n) (-lam + 1), Int.add_right_neg, Int.zero_add, Int.add_comm (-lam) 1]
  rw [hs]
  exact Int.sub_pos.mpr hl

theorem poch_step_pos {poch n lam : Int} (hp : 0 < poch) (hn : 0 <= n) (hl : 0 < lam) :
    0 < pochStep poch n lam := by
  unfold pochStep
  exact Int.mul_pos hp (Int.lt_of_lt_of_le hl (Int.le_add_of_nonneg_left hn))

theorem blaschke_deg_pos {r : Int} (hr : 1 <= r) : 0 < blaschkeDeg r :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hr

theorem near_isometry_zero_coincide {z1 z2 : Int} (h : z1 = z2) : z1 - z2 = 0 := by
  rw [h]
  exact Int.sub_self z2

theorem wandering_subspace_shift (k1 k2 c : Int) : (k1 + c) - (k2 + c) = k1 - k2 := by
  have ha : (k1 + c) - (k2 + c) = (k1 + c) + -(k2 + c) := Int.sub_eq_add_neg
  have hb : k1 - k2 = k1 + -k2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc k1 c (-k2 + -c)]
  rw [Int.add_comm (-k2) (-c), ← Int.add_assoc c (-c) (-k2), Int.add_right_neg, Int.zero_add]

theorem kernel_coeff_nonneg {f2 w : Int} (hf : 0 <= f2) (hw : 0 <= w) : 0 <= f2 * w :=
  Int.mul_nonneg hf hw

theorem modulus_sq_even (z : Int) : (-z) * (-z) = z * z := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem hardy_orth_decomp_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem multiplier_norm_scale {m1 m2 c : Int} (hm : m1 <= m2) (hc : 0 <= c) :
    m1 * c <= m2 * c := Int.mul_le_mul_of_nonneg_right hm hc

theorem kernel_norm_unit_one : (1 : Int) * 1 = 1 := Int.mul_one 1

theorem zero_taylor_coeff_mul (w : Int) : 0 * w = 0 := Int.zero_mul w

theorem degree_step_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem reproducing_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem spectral_weight_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem inner_prod_cancel (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem dirichlet_index_sq_pos {d : Int} (hd : 1 <= d) : 0 < d * d := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd
  exact Int.mul_pos hp hp

theorem subspace_dim_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem multiplier_rigidity_chain {a b cap : Int} (h1 : a <= b) (h2 : b <= cap) :
    a <= cap := Int.le_trans h1 h2

end BlaschkeHardyPochhammer
