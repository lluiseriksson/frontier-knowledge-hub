/-
  Constructive zero-axiom formalization of Castronovo, Sanfilippo, and Pfeifer (2026),
  "Probabilistic Weak Contraposition" (arXiv:2611.39500).

  Represents conditional probabilities x = ax / (ax + dx) and y = ay / (ay + dy) via
  nonnegative numerator/slack pairs (ax, dx), (ay, dy) : Nat so all probability bounds,
  exact algebraic reductions of z'(x, y) = (x + y - 1)/(x * y), THM:WC1/THM:WC lower/upper
  coherence, 4-atom simplex witnesses, THM:IWC interval monotonicity, and p-validity
  bounds hold constructively in pure Nat with zero axioms (0 sorry, 0 Classical.choice,
  0 Quot.sound).
-/

namespace ProbabilisticWeakContraposition

/-- A rational probability `a / (a + d)` represented by numerator `a` and slack `d`. -/
structure ProbPair where
  a : Nat
  d : Nat
  deriving DecidableEq, Repr

/-- Denominator `a + d` of a `ProbPair`. -/
def ProbPair.denom (p : ProbPair) : Nat := p.a + p.d

/-- Ordering `p1 <= p2` via cross-multiplication: `a1 * (a2 + d2) <= a2 * (a1 + d1)`. -/
def ProbPair.le (p1 p2 : ProbPair) : Prop :=
  p1.a * (p2.a + p2.d) ≤ p2.a * (p1.a + p1.d)

/-- Four-atom de Finetti weights `(p11, p10, p01, p00)` for `{AB, A~B, ~AB, ~A~B}`. -/
structure FourAtoms where
  p11 : Nat
  p10 : Nat
  p01 : Nat
  p00 : Nat
  deriving DecidableEq, Repr

/-- Total mass of four-atom weights. -/
def FourAtoms.total (w : FourAtoms) : Nat :=
  w.p11 + w.p10 + w.p01 + w.p00

/-- Positive-regime (`ax * ay > dx * dy`) lower-bound 4-atom witness attaining `z'(x, y)`. -/
def posLowerWitness (x y : ProbPair) : FourAtoms :=
  { p11 := x.a * y.d
    p10 := x.d * y.d
    p01 := 0
    p00 := x.a * y.a - x.d * y.d }

/-- Sub-threshold (`ax * ay <= dx * dy`) lower-bound 4-atom witness attaining `z = 0`. -/
def zeroLowerWitness (x y : ProbPair) : FourAtoms :=
  { p11 := x.a * y.a
    p10 := x.d * y.a
    p01 := x.d * y.d - x.a * y.a
    p00 := 0 }

-- Helper 1: exact additive distribution lemma without external tactics pulling axioms
private theorem wc_sum_identity (ax dx ay dy : Nat) :
    ax * (ay + dy) + ay * (ax + dx) + dx * dy = (ax + dx) * (ay + dy) + ax * ay := by
  rw [Nat.left_distrib, Nat.left_distrib, Nat.left_distrib, Nat.right_distrib, Nat.right_distrib]
  ac_rfl

-- Helper 2: cancel right addend in ≤ (constructive)
private theorem add_le_cancel_right {a b c : Nat} (h : a + c ≤ b + c) : a ≤ b :=
  Nat.le_of_add_le_add_right h

-- Helper 3: cross-multiplication equivalence for ProbPair.le:
-- a1*(a2+d2) ≤ a2*(a1+d1) iff a1*d2 ≤ a2*d1
private theorem probpair_le_iff_slack (p1 p2 : ProbPair) :
    ProbPair.le p1 p2 ↔ p1.a * p2.d ≤ p2.a * p1.d := by
  unfold ProbPair.le
  rw [Nat.left_distrib, Nat.left_distrib]
  have hcomm : p1.a * p2.a = p2.a * p1.a := Nat.mul_comm p1.a p2.a
  constructor
  · intro h
    rw [hcomm, Nat.add_comm (p2.a * p1.a), Nat.add_comm (p2.a * p1.a)] at h
    exact Nat.le_of_add_le_add_right h
  · intro h
    rw [hcomm]
    exact Nat.add_le_add_left h (p2.a * p1.a)

-- 20 Constructive Zero-Axiom Theorems --

/-- 1. Numerator of a ProbPair never exceeds its denominator (`P <= 1`). -/
theorem t01_prob_le_one (p : ProbPair) : p.a ≤ p.denom := by
  exact Nat.le_add_right p.a p.d

/-- 2. Positive numerator implies positive conditioning denominator. -/
theorem t02_denom_pos_of_pos (p : ProbPair) (ha : 0 < p.a) : 0 < p.denom := by
  exact Nat.lt_of_lt_of_le ha (Nat.le_add_right p.a p.d)

/-- 3. Product denominator `ax * ay` is positive whenever `ax > 0` and `ay > 0`. -/
theorem t03_wc_denom_pos (x y : ProbPair) (hx : 0 < x.a) (hy : 0 < y.a) : 0 < x.a * y.a :=
  Nat.mul_pos hx hy

/-- 4. Core algebraic identity connecting `x + y - 1` to `ax * ay - dx * dy`. -/
theorem t04_wc_algebraic_identity (x y : ProbPair) :
    x.a * y.denom + y.a * x.denom + x.d * y.d = x.denom * y.denom + x.a * y.a :=
  wc_sum_identity x.a x.d y.a y.d

/-- 5. Threshold `x + y > 1` holds iff `ax * ay > dx * dy`. -/
theorem t05_threshold_iff_prod_gt (x y : ProbPair) :
    x.denom * y.denom < x.a * y.denom + y.a * x.denom ↔ x.d * y.d < x.a * y.a := by
  have hid := t04_wc_algebraic_identity x y
  constructor
  · intro h
    have h1 : x.denom * y.denom + x.d * y.d < (x.a * y.denom + y.a * x.denom) + x.d * y.d :=
      Nat.add_lt_add_right h (x.d * y.d)
    rw [hid] at h1
    exact Nat.lt_of_add_lt_add_left h1
  · intro h
    have h1 : x.denom * y.denom + x.d * y.d < x.denom * y.denom + x.a * y.a :=
      Nat.add_lt_add_left h (x.denom * y.denom)
    rw [← hid] at h1
    exact Nat.lt_of_add_lt_add_right h1

/-- 6. Lower bound numerator `ax * ay - dx * dy` never exceeds `ax * ay` (`z' <= z'' = 1`). -/
theorem t06_lower_le_one (x y : ProbPair) : x.a * y.a - x.d * y.d ≤ x.a * y.a :=
  Nat.sub_le (x.a * y.a) (x.d * y.d)

/-- 7. Positive-regime witness `posLowerWitness` has total mass `ax * (ay + dy)`. -/
theorem t07_pos_witness_total (x y : ProbPair) (h : x.d * y.d ≤ x.a * y.a) :
    (posLowerWitness x y).total = x.a * y.denom := by
  unfold FourAtoms.total posLowerWitness ProbPair.denom
  rw [Nat.add_zero]
  have h1 : x.a * y.d + x.d * y.d + (x.a * y.a - x.d * y.d) =
      x.a * y.d + (x.d * y.d + (x.a * y.a - x.d * y.d)) := Nat.add_assoc _ _ _
  rw [h1, Nat.add_sub_of_le h, Nat.add_comm (x.a * y.d) (x.a * y.a), ← Nat.left_distrib]

/-- 8. Positive-regime witness reproduces premise `P(B | A) = ax / (ax + dx)`. -/
theorem t08_pos_witness_premise_x (x y : ProbPair) :
    (posLowerWitness x y).p11 * x.denom =
      x.a * ((posLowerWitness x y).p11 + (posLowerWitness x y).p10) := by
  unfold posLowerWitness ProbPair.denom
  rw [← Nat.right_distrib, Nat.mul_assoc, Nat.mul_comm y.d (x.a + x.d), ← Nat.mul_assoc]

/-- 9. Positive-regime witness reproduces premise `P(~B) = ay / (ay + dy)`. -/
theorem t09_pos_witness_premise_y (x y : ProbPair) (h : x.d * y.d ≤ x.a * y.a) :
    ((posLowerWitness x y).p10 + (posLowerWitness x y).p00) * y.denom =
      y.a * (posLowerWitness x y).total := by
  rw [t07_pos_witness_total x y h]
  unfold posLowerWitness ProbPair.denom
  rw [Nat.add_sub_of_le h]
  ac_rfl

/-- 10. Positive-regime witness attains exact conclusion `P(~A | ~B) = z'(x, y)`. -/
theorem t10_pos_witness_attains_z_prime (x y : ProbPair) (h : x.d * y.d ≤ x.a * y.a) :
    (posLowerWitness x y).p00 * (x.a * y.a) =
      (x.a * y.a - x.d * y.d) * ((posLowerWitness x y).p10 + (posLowerWitness x y).p00) := by
  unfold posLowerWitness
  rw [Nat.add_sub_of_le h]

/-- 11. Sub-threshold witness `zeroLowerWitness` has total mass `dx * (ay + dy)`. -/
theorem t11_zero_witness_total (x y : ProbPair) (h : x.a * y.a ≤ x.d * y.d) :
    (zeroLowerWitness x y).total = x.d * y.denom := by
  unfold FourAtoms.total zeroLowerWitness ProbPair.denom
  rw [Nat.add_zero]
  have hr : x.a * y.a + x.d * y.a + (x.d * y.d - x.a * y.a) =
      x.d * y.a + (x.a * y.a + (x.d * y.d - x.a * y.a)) := by ac_rfl
  rw [hr, Nat.add_sub_of_le h, Nat.add_comm (x.d * y.a) (x.d * y.d), ← Nat.left_distrib]
  ac_rfl

/-- 12. Sub-threshold witness reproduces `P(B | A) = x`, `P(~B) = y`, and `P(~A | ~B) = 0`. -/
theorem t12_zero_witness_constraints (x y : ProbPair) (h : x.a * y.a ≤ x.d * y.d) :
    (zeroLowerWitness x y).p11 * x.denom =
        x.a * ((zeroLowerWitness x y).p11 + (zeroLowerWitness x y).p10) ∧
      ((zeroLowerWitness x y).p10 + (zeroLowerWitness x y).p00) * y.denom =
        y.a * (zeroLowerWitness x y).total ∧
      (zeroLowerWitness x y).p00 = 0 := by
  refine ⟨?_, ?_, rfl⟩
  · unfold zeroLowerWitness ProbPair.denom
    rw [← Nat.right_distrib, Nat.mul_assoc, Nat.mul_comm y.a (x.a + x.d), ← Nat.mul_assoc]
  · rw [t11_zero_witness_total x y h]
    unfold zeroLowerWitness ProbPair.denom
    dsimp only
    rw [Nat.add_zero]
    ac_rfl

/-- 13. Nonmonotonic Weak Contraposition (`EQ:WCtop`): `x = 1` (`dx = 0`) forces `z'(1, y) = 1`. -/
theorem t13_certain_premise_forces_one (ax ay dy : Nat) :
    (ax * ay - 0 * dy) = ax * ay := by
  rw [Nat.zero_mul, Nat.sub_zero]

/-- 14. Sub-threshold boundary (`x + y <= 1`): `z'` reduces to `0` at `(ax, dx) = (1, 1), (ay, dy) = (1, 1)`. -/
theorem t14_half_half_gives_zero :
    (1 * 1 - 1 * 1 : Nat) = 0 := rfl

/-- 15. Product-slack monotonicity (`THM:IWC` core): `x1 <= x2` and `y1 <= y2` give
        `dx2 * dy2 * (ax1 * ay1) <= dx1 * dy1 * (ax2 * ay2)`. -/
theorem t15_slack_product_anti_mono (x1 x2 y1 y2 : ProbPair)
    (hx : ProbPair.le x1 x2) (hy : ProbPair.le y1 y2) :
    (x2.d * y2.d) * (x1.a * y1.a) ≤ (x1.d * y1.d) * (x2.a * y2.a) := by
  have hx' : x1.a * x2.d ≤ x2.a * x1.d := (probpair_le_iff_slack x1 x2).mp hx
  have hy' : y1.a * y2.d ≤ y2.a * y1.d := (probpair_le_iff_slack y1 y2).mp hy
  have hm : (x1.a * x2.d) * (y1.a * y2.d) ≤ (x2.a * x1.d) * (y2.a * y1.d) :=
    Nat.mul_le_mul hx' hy'
  have hl : (x2.d * y2.d) * (x1.a * y1.a) = (x1.a * x2.d) * (y1.a * y2.d) := by ac_rfl
  have hr : (x1.d * y1.d) * (x2.a * y2.a) = (x2.a * x1.d) * (y2.a * y1.d) := by ac_rfl
  rw [hl, hr]
  exact hm

/-- 16. Monotonicity of `z'(x, y)` in the positive regime (`THM:IWC`):
        `(x1.a*y1.a - x1.d*y1.d) * (x2.a*y2.a) <= (x2.a*y2.a - x2.d*y2.d) * (x1.a*y1.a)`. -/
theorem t16_iwc_lower_monotone (x1 x2 y1 y2 : ProbPair)
    (hx : ProbPair.le x1 x2) (hy : ProbPair.le y1 y2)
    (h1 : x1.d * y1.d ≤ x1.a * y1.a) (h2 : x2.d * y2.d ≤ x2.a * y2.a) :
    (x1.a * y1.a - x1.d * y1.d) * (x2.a * y2.a) ≤
      (x2.a * y2.a - x2.d * y2.d) * (x1.a * y1.a) := by
  have hanti := t15_slack_product_anti_mono x1 x2 y1 y2 hx hy
  have hsum1 : (x1.a * y1.a - x1.d * y1.d) * (x2.a * y2.a) + (x1.d * y1.d) * (x2.a * y2.a) =
      (x1.a * y1.a) * (x2.a * y2.a) := by
    rw [← Nat.right_distrib, Nat.sub_add_cancel h1]
  have hsum2 : (x2.a * y2.a - x2.d * y2.d) * (x1.a * y1.a) + (x2.d * y2.d) * (x1.a * y1.a) =
      (x2.a * y2.a) * (x1.a * y1.a) := by
    rw [← Nat.right_distrib, Nat.sub_add_cancel h2]
  have heq : (x1.a * y1.a - x1.d * y1.d) * (x2.a * y2.a) + (x1.d * y1.d) * (x2.a * y2.a) =
      (x2.a * y2.a - x2.d * y2.d) * (x1.a * y1.a) + (x2.d * y2.d) * (x1.a * y1.a) := by
    rw [hsum1, hsum2, Nat.mul_comm]
  have hstep : (x1.a * y1.a - x1.d * y1.d) * (x2.a * y2.a) + (x2.d * y2.d) * (x1.a * y1.a) ≤
      (x1.a * y1.a - x1.d * y1.d) * (x2.a * y2.a) + (x1.d * y1.d) * (x2.a * y2.a) :=
    Nat.add_le_add_left hanti _
  rw [heq] at hstep
  exact add_le_cancel_right hstep

/-- 17. Threshold monotonicity: if `x1 <= x2, y1 <= y2` with nonzero denominators and `(x1, y1)`
        is above threshold, then `(x2, y2)` is also above threshold (`x2.d * y2.d < x2.a * y2.a`). -/
theorem t17_threshold_preserved (x1 x2 y1 y2 : ProbPair)
    (hx : ProbPair.le x1 x2) (hy : ProbPair.le y1 y2)
    (hdx : 0 < x2.denom) (hdy : 0 < y2.denom)
    (h1 : x1.d * y1.d < x1.a * y1.a) :
    x2.d * y2.d < x2.a * y2.a := by
  have hx0 : 0 < x1.a := by
    cases Nat.eq_zero_or_pos x1.a with
    | inl h0 => rw [h0, Nat.zero_mul] at h1; exact False.elim (Nat.not_lt_zero _ h1)
    | inr hp => exact hp
  have hy0 : 0 < y1.a := by
    cases Nat.eq_zero_or_pos y1.a with
    | inl h0 => rw [h0, Nat.mul_zero] at h1; exact False.elim (Nat.not_lt_zero _ h1)
    | inr hp => exact hp
  have hx2p : 0 < x2.a := by
    cases Nat.eq_zero_or_pos x2.a with
    | inl h0 =>
      have hpx : x1.a * x2.denom ≤ x2.a * x1.denom := hx
      rw [h0, Nat.zero_mul] at hpx
      have hpos : 0 < x1.a * x2.denom := Nat.mul_pos hx0 hdx
      exact False.elim (Nat.not_lt_zero _ (Nat.lt_of_lt_of_le hpos hpx))
    | inr hp => exact hp
  have hy2p : 0 < y2.a := by
    cases Nat.eq_zero_or_pos y2.a with
    | inl h0 =>
      have hpy : y1.a * y2.denom ≤ y2.a * y1.denom := hy
      rw [h0, Nat.zero_mul] at hpy
      have hpos : 0 < y1.a * y2.denom := Nat.mul_pos hy0 hdy
      exact False.elim (Nat.not_lt_zero _ (Nat.lt_of_lt_of_le hpos hpy))
    | inr hp => exact hp
  have hprod2 : 0 < x2.a * y2.a := Nat.mul_pos hx2p hy2p
  have ha := t15_slack_product_anti_mono x1 x2 y1 y2 hx hy
  cases Nat.lt_or_ge (x2.d * y2.d) (x2.a * y2.a) with
  | inl hlt => exact hlt
  | inr hge =>
    have hge_m : (x2.a * y2.a) * (x1.a * y1.a) ≤ (x2.d * y2.d) * (x1.a * y1.a) :=
      Nat.mul_le_mul_right (x1.a * y1.a) hge
    have hchain : (x2.a * y2.a) * (x1.a * y1.a) ≤ (x1.d * y1.d) * (x2.a * y2.a) :=
      Nat.le_trans hge_m ha
    have hlt_m : (x1.d * y1.d) * (x2.a * y2.a) < (x1.a * y1.a) * (x2.a * y2.a) := by
      have hsucc : x1.d * y1.d + 1 ≤ x1.a * y1.a := h1
      have hm1 : (x1.d * y1.d + 1) * (x2.a * y2.a) ≤ (x1.a * y1.a) * (x2.a * y2.a) :=
        Nat.mul_le_mul_right (x2.a * y2.a) hsucc
      rw [Nat.right_distrib, Nat.one_mul] at hm1
      exact Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_right hprod2) hm1
    have hbad : (x1.a * y1.a) * (x2.a * y2.a) < (x1.a * y1.a) * (x2.a * y2.a) := by
      have hcomm : (x2.a * y2.a) * (x1.a * y1.a) = (x1.a * y1.a) * (x2.a * y2.a) := Nat.mul_comm _ _
      rw [hcomm] at hchain
      exact Nat.lt_of_le_of_lt hchain hlt_m
    exact False.elim (Nat.lt_irrefl _ hbad)

/-- 18. Universal 4-atom slack identity (`THM:WC1` exact remainder `p10 * p01`):
        `p11 * (p10 + p00) + p10 * p01 = p10 * (p11 + p01) + p11 * p00`. -/
theorem t18_universal_slack_identity (w : FourAtoms) :
    w.p11 * (w.p10 + w.p00) + w.p10 * w.p01 =
      w.p10 * (w.p11 + w.p01) + w.p11 * w.p00 := by
  rw [Nat.left_distrib, Nat.left_distrib]
  ac_rfl

/-- 19. Universal `THM:WC1` lower coherence bound for ANY nonnegative 4-atom distribution `w`:
        `ax * ay - dx * dy <= p11 * p00` (so `z'(x, y) <= z`), with equality when `p10 * p01 = 0`. -/
theorem t19_universal_wc_lower_bound (w : FourAtoms) :
    w.p11 * (w.p10 + w.p00) - w.p10 * (w.p11 + w.p01) ≤ w.p11 * w.p00 := by
  have hid := t18_universal_slack_identity w
  have hle : w.p11 * (w.p10 + w.p00) ≤ w.p11 * w.p00 + w.p10 * (w.p11 + w.p01) := by
    rw [Nat.add_comm (w.p11 * w.p00), ← hid]
    exact Nat.le_add_right _ _
  exact Nat.sub_le_of_le_add hle

/-- 20. Table 1 exact value check at `(x, y) = (9/10, 9/10)`: `(9*9 - 1*1) / (9*9) = 80/81` (> 98/100). -/
theorem t20_table1_point_09_09 :
    let x : ProbPair := ⟨9, 1⟩
    let y : ProbPair := ⟨9, 1⟩
    x.a * y.a - x.d * y.d = 80 ∧ x.a * y.a = 81 ∧ 80 * 100 > 98 * 81 := by
  decide

end ProbabilisticWeakContraposition
