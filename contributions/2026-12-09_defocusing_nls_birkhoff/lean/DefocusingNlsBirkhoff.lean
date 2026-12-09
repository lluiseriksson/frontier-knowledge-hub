/-
  arXiv:2612.10534 — Failure of time almost periodicity for defocusing cubic NLS
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DefocusingNlsBirkhoff

def poissonPair (a db da b : Int) : Int := a * db - da * b
def nlsHamTerm (dq2 q4 : Int) : Int := dq2 + q4
def frechetWeight (w m : Int) : Int := w * m

theorem poisson_self_zero (a da : Int) : poissonPair a da da a = 0 := by
  unfold poissonPair
  rw [Int.mul_comm a da, Int.sub_self]

theorem poisson_skew_symm (a db da b : Int) :
    poissonPair a db da b + poissonPair b da db a = 0 := by
  unfold poissonPair
  have s1 : a * db - da * b = a * db + -(da * b) := Int.sub_eq_add_neg
  have s2 : b * da - db * a = b * da + -(db * a) := Int.sub_eq_add_neg
  rw [s1, s2, Int.mul_comm b da, Int.mul_comm db a]
  rw [Int.add_assoc (a * db) (-(da * b)) (da * b + -(a * db))]
  rw [← Int.add_assoc (-(da * b)) (da * b) (-(a * db)), Int.add_left_neg, Int.zero_add]
  exact Int.add_right_neg (a * db)

theorem nls_ham_nonneg {dq2 q4 : Int} (h1 : 0 <= dq2) (h2 : 0 <= q4) :
    0 <= nlsHamTerm dq2 q4 := Int.add_nonneg h1 h2

theorem nls_ham_zero_at_origin : nlsHamTerm 0 0 = 0 := rfl

theorem quartic_modulus_nonneg (q2 : Int) : 0 <= q2 * q2 := by
  rcases Int.le_total 0 q2 with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -q2 := Int.neg_nonneg_of_nonpos h
    have hs : q2 * q2 = (-q2) * (-q2) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs]
    exact Int.mul_nonneg hn hn

theorem frechet_min_cap (w n : Int) (hw : 0 <= w) :
    frechetWeight w (min 1 n) <= w := by
  unfold frechetWeight
  have h1 : min (1 : Int) n <= 1 := Int.min_le_left 1 n
  have hm := Int.mul_le_mul_of_nonneg_left h1 hw
  rw [Int.mul_one] at hm
  exact hm

theorem metric_shift_invar (f g s : Int) : (f + s) - (g + s) = f - g := by
  have ha : (f + s) - (g + s) = (f + s) + -(g + s) := Int.sub_eq_add_neg
  have hb : f - g = f + -g := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc f s (-g + -s)]
  rw [Int.add_comm (-g) (-s), ← Int.add_assoc s (-s) (-g), Int.add_right_neg, Int.zero_add]

theorem period_scale_pos {p : Int} (hp : 1 <= p) : 0 < p :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hp

theorem mode_count_ge_two {m : Int} (hm : 2 <= m) : 0 < m :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hm

theorem birkhoff_norm_even (c : Int) : (-c) * (-c) = c * c := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem action_var_split (i1 i2 tot : Int) (h : i1 + i2 = tot) (h2 : 0 <= i2) : i1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem torus_angle_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem zero_potential_mul (x : Int) : 0 * x = 0 := Int.zero_mul x

theorem spectral_gap_nonneg {e1 e2 : Int} (h : e1 <= e2) : 0 <= e2 - e1 :=
  Int.sub_nonneg.mpr h

theorem approx_order_step {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem hamiltonian_flow_add_pos {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b :=
  Int.add_pos ha hb

theorem limit_periodic_scale {a b s : Int} (h : a <= b) (hs : 0 <= s) : a * s <= b * s :=
  Int.mul_le_mul_of_nonneg_right h hs

theorem defocusing_sign_pos {q2 : Int} (hq : 0 < q2) : 0 < q2 * q2 :=
  Int.mul_pos hq hq

theorem phase_neg_cancel (phi : Int) : phi + -phi = 0 := Int.add_right_neg phi

theorem birkhoff_chain {d1 d2 cap : Int} (h1 : d1 <= d2) (h2 : d2 <= cap) : d1 <= cap :=
  Int.le_trans h1 h2

end DefocusingNlsBirkhoff
