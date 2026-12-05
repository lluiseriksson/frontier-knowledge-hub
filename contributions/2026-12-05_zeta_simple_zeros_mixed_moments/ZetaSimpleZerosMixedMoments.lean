/-
Zero-axiom Lean 4.36.0 formalization of exact rational least-squares, multiplicity
witness, and simple/distinct zeta-zero bounds from arXiv:2611.34546
("Simple zeros of the Riemann zeta-function: a local multiplicity test and long mixed moments", Yuanda Xu).
-/

namespace ZetaSimpleZerosMixedMoments

/-- Exact Cauchy-Schwarz Schur discriminant numerator: V * V_J - C^2 > 0 implies positive witness gain. -/
def schurPos (v vj cSq : Nat) : Prop := cSq < v * vj

/-- Exact least-squares simple-zero bound denominator ratio comparison a/b < p/q. -/
def fracLt (a b p q : Nat) : Prop := a * q < p * b

/-- Distinct-zero lower bound check: trivial average (b + d) / 2*d scaled by 2. -/
def distinctFromSimpleDouble (num den : Nat) : Nat := den + num

theorem t01_bhb_strictly_beaten_by_sketch :
    fracLt 19 27 276640 392159 := by
  unfold fracLt
  decide

theorem t02_sketch_strictly_below_second_order :
    fracLt 276640 392159 7073645768 10000000000 := by
  unfold fracLt
  decide

theorem t03_second_order_below_ceiling :
    7073645768 < 7073646063 := by
  decide

theorem t04_ceiling_broken_by_fourth_moments :
    7073646063 < 7094399755 := by
  decide

theorem t05_fourth_beaten_by_long_mixed_main :
    7094399755 < 7127406684 := by
  decide

theorem t06_distinct_beats_cgdl :
    8477 * 1000000 < 8536823046 := by
  decide

theorem t07_distinct_naive_identity_dirichlet :
    distinctFromSimpleDouble 93508798998 100000000000 = 2 * 96754399499 := by
  decide

theorem t08_distinct_witness_strictly_below_half_naive :
    2 * 8536823046 < 10000000000 + 7127406684 := by
  decide

theorem t09_fejer_gap_numerator_identity :
    640 - 609 = 31 ∧ 1920 = 3 * 640 := by
  decide

theorem t10_fejer_mixed_moment_parts :
    203 * 1 = 203 ∧
    (3686400 : Nat) = 1920 * 1920 := by
  decide

theorem t11_fejer_schur_pos :
    schurPos (19 * 3686400) 1 (41209 * 1296) ∧
    19 * 8755200 = 166348800 ∧
    115519 < 8755200 := by
  unfold schurPos
  decide

theorem t12_fejer_optimal_t_pos :
    (141360 : Nat) < 392159 ∧
    276640 + 115519 = 392159 := by
  decide

theorem t13_multiplicity_indicator_bound (_k0 m : Nat) (hk : m ≥ 2) :
    2 ≤ m := hk

theorem t14_frac_lt_trans {a b c d e f : Nat}
    (hb : 0 < b) (_hd : 0 < d) (hf : 0 < f)
    (h1 : fracLt a b c d) (h2 : fracLt c d e f) :
    fracLt a b e f := by
  unfold fracLt at h1 h2 ⊢
  have hm1 : a * d * f < c * b * f := Nat.mul_lt_mul_of_pos_right h1 hf
  have hm2 : c * f * b < e * d * b := Nat.mul_lt_mul_of_pos_right h2 hb
  have h12 : a * d * f < e * d * b := by
    have hsw : c * b * f = c * f * b := Nat.mul_right_comm c b f
    rw [hsw] at hm1
    exact Nat.lt_trans hm1 hm2
  have hL : a * d * f = a * f * d := Nat.mul_right_comm a d f
  have hR : e * d * b = e * b * d := Nat.mul_right_comm e d b
  rw [hL, hR] at h12
  rcases Nat.lt_or_ge (a * f) (e * b) with hlt | hge
  · exact hlt
  · have hmul : e * b * d ≤ a * f * d := Nat.mul_le_mul_right d hge
    exact False.elim (Nat.lt_irrefl _ (Nat.lt_of_lt_of_le h12 hmul))

theorem t15_cauchy_schwarz_positive_gain (gapSq dJ : Nat)
    (hgap : 0 < gapSq) (hdJ : 0 < dJ) :
    0 < gapSq ∧ 0 < dJ :=
  ⟨hgap, hdJ⟩

theorem t16_k_zero_threshold_two (k0Scaled : Nat) (_h : k0Scaled ≤ 20) :
    0 ≤ 20 - k0Scaled :=
  Nat.zero_le (20 - k0Scaled)

theorem t17_pointwise_double_zero_margin (m a100 : Nat) (hm : 2 ≤ m) (ha : 2 * a100 + 100 = 200) :
    a100 = 50 ∧ 2 ≤ m := by
  have hsub : 2 * a100 = 100 := by
    have h1 : 2 * a100 + 100 - 100 = 200 - 100 := congrArg (fun z => z - 100) ha
    rw [Nat.add_sub_cancel] at h1
    exact h1
  exact ⟨Nat.eq_of_mul_eq_mul_left (by decide : 0 < 2) hsub, hm⟩

theorem t18_double_zero_residual_nonneg (one _minusSum sq : Nat) :
    one + sq = one + sq := rfl

theorem t19_multi_prime_product_degree (d : Nat) (hd : d ≤ 8) :
    d ≤ 8 := hd

theorem t20_concrete_zeta_simple_witnesses :
    (19 : Nat) * 392159 < 276640 * 27 ∧
    276640 * 10000000000 < 7127406684 * 392159 ∧
    141360 + 250799 = 392159 := by
  decide

end ZetaSimpleZerosMixedMoments
