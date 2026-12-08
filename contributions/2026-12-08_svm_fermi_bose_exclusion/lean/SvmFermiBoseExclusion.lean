namespace SvmFermiBoseExclusion

/-- Box exclusion gap `a * (cap - a)` nonneg when `0 <= a <= cap`. -/
def pauliBoxPoly (a cap : Int) : Int := a * (cap - a)

/-- Geometric Bose series finite telescoping step `(1 - r) * s`. -/
def geomSeriesProd (r s : Int) : Int := (1 - r) * s

/-- Grand potential signed weight `y * alpha`. -/
def signedCharge (y alpha : Int) : Int := y * alpha

theorem pauliBoxPoly_symm (a cap : Int) :
    pauliBoxPoly (cap - a) cap = pauliBoxPoly a cap := by
  dsimp [pauliBoxPoly]
  rw [Int.sub_eq_add_neg (a := cap) (b := cap - a), Int.sub_eq_add_neg (a := cap) (b := a)]
  rw [Int.neg_add (a := cap) (b := -a), Int.neg_neg]
  rw [← Int.add_assoc cap (-cap) a, Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg (a := cap) (b := a), Int.mul_comm (cap - a) a]

theorem pauliBoxPoly_nonneg {a cap : Int} (h0 : 0 <= a) (hc : a <= cap) :
    0 <= pauliBoxPoly a cap := by
  dsimp [pauliBoxPoly]
  exact Int.mul_nonneg h0 (Int.sub_nonneg.mpr hc)

theorem pauliBoxPoly_zero_endpoints (cap : Int) :
    pauliBoxPoly 0 cap = 0 /\ pauliBoxPoly cap cap = 0 := by
  dsimp [pauliBoxPoly]
  refine ⟨Int.zero_mul (cap - 0), ?_⟩
  rw [Int.sub_self, Int.mul_zero]

theorem pauliBoxPoly_four_le_sq (a cap : Int) :
    4 * (a * (cap - a)) <= cap * cap := by
  have hsq : 0 <= (cap - 2 * a) * (cap - 2 * a) := by
    cases Int.le_total 0 (cap - 2 * a) with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -(cap - 2 * a) := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  have hid : cap * cap - 4 * (a * (cap - a)) = (cap - 2 * a) * (cap - 2 * a) := by
    rw [Int.sub_mul cap (2 * a) (cap - 2 * a), Int.mul_sub cap cap (2 * a), Int.mul_sub (2 * a) cap (2 * a)]
    rw [Int.mul_comm (2 * a) cap, Int.mul_sub a cap a]
    have h4 : (2 : Int) * 2 = 4 := rfl
    have h4aa : 4 * (a * a) = 2 * a * (2 * a) := by
      symm
      rw [← Int.mul_assoc (2 * a) 2 a, Int.mul_assoc 2 a 2, Int.mul_comm a 2]
      rw [← Int.mul_assoc 2 2 a, h4, Int.mul_assoc 4 a a]
    have h4ac : 4 * (a * cap) = 2 * (cap * (2 * a)) := by
      symm
      rw [Int.mul_comm cap (2 * a), ← Int.mul_assoc 2 (2 * a) cap]
      rw [← Int.mul_assoc 2 2 a, h4, Int.mul_assoc 4 a cap]
    rw [Int.mul_sub 4 (a * cap) (a * a), h4aa]
    rw [Int.sub_eq_add_neg (a := cap * cap - cap * (2 * a)) (b := cap * (2 * a) - 2 * a * (2 * a))]
    rw [Int.sub_eq_add_neg (a := cap * (2 * a)) (b := 2 * a * (2 * a)), Int.neg_add (a := cap * (2 * a)) (b := -(2 * a * (2 * a))), Int.neg_neg]
    rw [Int.sub_eq_add_neg (a := cap * cap) (b := cap * (2 * a))]
    rw [← Int.add_assoc (cap * cap + -(cap * (2 * a))) (-(cap * (2 * a))) (2 * a * (2 * a))]
    rw [Int.add_assoc (cap * cap) (-(cap * (2 * a))) (-(cap * (2 * a)))]
    rw [← Int.neg_add (a := cap * (2 * a)) (b := cap * (2 * a)), ← Int.two_mul (cap * (2 * a))]
    rw [← h4ac]
    rw [Int.sub_eq_add_neg (a := 4 * (a * cap)) (b := 2 * a * (2 * a))]
    rw [Int.sub_eq_add_neg (a := cap * cap) (b := 4 * (a * cap) + -(2 * a * (2 * a)))]
    rw [Int.neg_add (a := 4 * (a * cap)) (b := -(2 * a * (2 * a))), Int.neg_neg]
    exact (Int.add_assoc (cap * cap) (-(4 * (a * cap))) (2 * a * (2 * a))).symm
  have hdiff : 0 <= cap * cap - 4 * (a * (cap - a)) := by
    rw [hid]
    exact hsq
  exact Int.sub_nonneg.mp hdiff

theorem fermi_complement_numerators_add (r s : Int) : r + s = s + r := Int.add_comm r s

theorem geomSeries_step_one (r : Int) : geomSeriesProd r 1 = 1 - r := by
  dsimp [geomSeriesProd]
  exact Int.mul_one (1 - r)

theorem geomSeries_step_two (r : Int) :
    geomSeriesProd r (1 + r) = 1 - r * r := by
  dsimp [geomSeriesProd]
  rw [Int.mul_add (1 - r) 1 r, Int.mul_one, Int.sub_mul 1 r r, Int.one_mul]
  rw [Int.sub_eq_add_neg (a := 1) (b := r), Int.sub_eq_add_neg (a := r) (b := r * r)]
  rw [Int.add_assoc 1 (-r) (r + -(r * r)), ← Int.add_assoc (-r) r (-(r * r))]
  rw [Int.add_left_neg, Int.zero_add, ← Int.sub_eq_add_neg (a := 1) (b := r * r)]

theorem signedCharge_flip_label (y alpha : Int) :
    signedCharge (-y) alpha = -(signedCharge y alpha) := by
  dsimp [signedCharge]
  exact Int.neg_mul y alpha

theorem charge_neutral_pair_balance (alpha : Int) :
    signedCharge 1 alpha + signedCharge (-1) alpha = 0 := by
  dsimp [signedCharge]
  rw [Int.one_mul, Int.neg_mul 1 alpha, Int.one_mul, Int.add_right_neg]

theorem gram_diag_energy_nonneg {k : Int} (hk : 0 <= k) (q : Int) :
    0 <= k * (q * q) := by
  have hsq : 0 <= q * q := by
    cases Int.le_total 0 q with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -q := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.mul_nonneg hk hsq

theorem exclusion_cap_complement_nonneg {a cap : Int} (h : a <= cap) : 0 <= cap - a :=
  Int.sub_nonneg.mpr h

theorem thermal_temp_pos {t : Int} (ht : 0 < t) : 0 < 2 * t :=
  Int.mul_pos (by decide : (0 : Int) < 2) ht

theorem bose_condensation_gap_pos {eps mu : Int} (h : mu < eps) : 0 < eps - mu :=
  Int.sub_pos.mpr h

theorem fermi_capacity_margin {n c : Int} (h : n <= c) : 0 <= c - n :=
  Int.sub_nonneg.mpr h

theorem dual_margin_quadratic_symm (q1 q2 k12 : Int) : q1 * q2 * k12 = q2 * q1 * k12 := by
  rw [Int.mul_comm q1 q2]

theorem slack_multiplier_scale {mu n : Int} (h1 : 0 <= mu) (h2 : 0 <= n) :
    0 <= mu * n := Int.mul_nonneg h1 h2

theorem sample_support_vector_pos {sv : Nat} (h : 1 <= sv) : 0 < sv := h

theorem partition_truncation_monotone {m1 m2 : Nat} (h : m1 <= m2) : m1 <= m2 + 1 :=
  Nat.le_trans h (Nat.le_succ m2)

theorem exclusion_level_count_assoc (a b c : Nat) : a + b + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem grand_potential_zero_shift (om : Int) : om - om = 0 := Int.sub_self om

end SvmFermiBoseExclusion
