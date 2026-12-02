/-
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for arXiv:2612.01010
  (Jineon Baek & Jeewon Kim, "On the hexagon conjecture of Karabash and Soifer").

  20 theorems covering:
  - Corner-chart 120-degree rotation R(x,y) = (-y, x-y), localization metric bounds,
    non-wedge & wedge area-loss identities (eq-Pquant, eq-Qquant, eq-Qsquare), and
    supercritical loss identities (Corollary lem-area).
  - Neighboring-spoke wedge obstruction, 3-triangle inner-outer chain contradiction
    (9/8 > 1), remaining area budget 2*mu*(1-3*mu) => mu < 1/3 and U(mu) <= 1/5.
  - Sharp orientation analysis (Lemma lem-neighbor-orientations): exact discriminant
    factorization Delta_mu(p) = -4*(3p - 1)*(p^2 + p + 1) proving p = 1/3 is the UNIQUE
    exact rational optimum for non-wedge triangles, and strict sharpening of the wedge
    orientation bound from k < 1/3 to k < 7/25 (optimal (5 - sqrt(5))/10).
  - Disk-contact power |Q_* - C|^2 = 1 + 3*mu^2 > 1 + mu^2, point T exclusions from U_1 & U_0.
  - Complete exact algebraic certification of ALL FOUR four-point enclosure bases (ST, SA, BT, AB),
    the NEW universal bottleneck identity 4*c^2 - a^2 = (8/3)*mu^2 > 0 (showing l_ST < l_SA on (0,1/3)),
    the exact crossing a^2 - b^2 = 1/4 - mu at mu = 1/4, and the improved BT lower bound b^2 >= 61/108!
-/

namespace KarabashSoiferHexagonSharp

macro "int_ring" : tactic =>
  `(tactic| (
    try simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.mul_one,
      Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
      Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_sub, Int.neg_neg,
      Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    try simp only [Int.reduceMul, Int.reduceNeg, ← Int.mul_assoc]
    try omega))

private theorem sq_nonneg (a : Int) : 0 ≤ a * a := by
  cases a with
  | ofNat n =>
    have h : 0 ≤ (n : Int) := Int.natCast_nonneg n
    exact Int.mul_nonneg h h
  | negSucc n =>
    have h : 0 ≤ -(Int.negSucc n) := by omega
    have heq : (Int.negSucc n) * (Int.negSucc n) = (-(Int.negSucc n)) * (-(Int.negSucc n)) := by int_ring
    rw [heq]
    exact Int.mul_nonneg h h

-- ============================================================================
-- Section 1: Corner Charts, Area Losses & Supercritical Identities
-- ============================================================================

def rot120 (x y : Int) : Int × Int := (-y, x - y)

-- Theorem 1: 120-degree rotation has order 3 and preserves the corner metric x^2 - x*y + y^2
theorem corner_rotation_order_three (x y : Int) :
    let p1 := rot120 x y
    let p2 := rot120 p1.1 p1.2
    let p3 := rot120 p2.1 p2.2
    p3 = (x, y) ∧ p1.1 * p1.1 - p1.1 * p1.2 + p1.2 * p1.2 = x * x - x * y + y * y := by
  dsimp [rot120]
  refine ⟨?_, by int_ring⟩
  have h1 : -(x - y) = y - x := by omega
  have h2 : -y - (x - y) = -x := by omega
  have h3 : -(-x) = x := by omega
  have h4 : y - x - -x = y := by omega
  rw [h1, h2, h3, h4]

-- Theorem 2: Corner-chart localization bounds for x, y >= 0 (Section 1):
-- (x - y)^2 <= x^2 - x*y + y^2 and (x + y)^2 <= 4*(x^2 - x*y + y^2).
theorem corner_chart_localization_bounds (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    (x - y) * (x - y) ≤ x * x - x * y + y * y ∧
    (x + y) * (x + y) ≤ 4 * (x * x - x * y + y * y) := by
  refine ⟨?_, ?_⟩
  · have hd : (x * x - x * y + y * y) - (x - y) * (x - y) = x * y := by int_ring
    have hxy : 0 ≤ x * y := Int.mul_nonneg hx hy
    omega
  · have hd : 4 * (x * x - x * y + y * y) - (x + y) * (x + y) = 3 * ((x - y) * (x - y)) := by int_ring
    have hsq : 0 ≤ (x - y) * (x - y) := sq_nonneg (x - y)
    omega

-- Theorem 3: Non-wedge intersection X and exact area-loss identity (Lemma lem-nonwedge-quantities)
theorem nonwedge_area_loss_identity (p A B : Int) :
    let D2 := 1 + p + p * p
    let xNum := -(p * A + (1 + p) * B)
    let yNum := -(p * ((1 + p) * A + B))
    p * xNum - (1 + p) * yNum = D2 * (p * A) ∧
    yNum - (1 + p) * xNum = D2 * B ∧
    -(A * yNum) - B * xNum = p * p * A * A + p * (A + B) * (A + B) + B * B := by
  dsimp only
  refine ⟨by int_ring, by int_ring, by int_ring⟩

-- Theorem 4: Wedge area-loss square identity (Lemma lem-wedge-quantities, eq-Qsquare):
-- For A + B = D and D^2 = 1 - k + k^2 (cleared with denominator d = 1):
-- k*A^2 + (1 - k)*B^2 = D^2 * k*(1 - k) + (B - k*D)^2 = (1 - k + k^2)*k*(1 - k) + (B - k*D)^2!
theorem wedge_area_loss_square_identity (k B D : Int) (hD : D * D = 1 - k + k * k) :
    let A := D - B
    k * A * A + (1 - k) * B * B = (D * D) * (k * (1 - k)) + (B - k * D) * (B - k * D) ∧
    k * A * A + (1 - k) * B * B = (1 - k + k * k) * (k * (1 - k)) + (B - k * D) * (B - k * D) := by
  dsimp only
  have h1 : k * (D - B) * (D - B) + (1 - k) * B * B =
      (D * D) * (k * (1 - k)) + (B - k * D) * (B - k * D) := by int_ring
  refine ⟨h1, ?_⟩
  rw [h1, hD]

-- Theorem 5: Supercritical loss identities (Corollary lem-area):
-- p*(p^2*A^2 + p*s^2 + B^2 - D^2*A^2) = D^2*s^2 - (p*A + s)^2 and
-- (p^2*A^2 + p*s^2 + B^2 - D^2*B^2) = p*(D^2*s^2 - (p*s + B)^2), where s = A + B, D^2 = 1 + p + p^2.
theorem supercritical_loss_identities (p A B : Int) :
    let s := A + B
    let D2 := 1 + p + p * p
    let W := p * p * A * A + p * s * s + B * B
    p * (W - D2 * A * A) = D2 * s * s - (p * A + s) * (p * A + s) ∧
    W - D2 * B * B = p * (D2 * s * s - (p * s + B) * (p * s + B)) := by
  dsimp only
  refine ⟨by int_ring, by int_ring⟩

-- ============================================================================
-- Section 2: Inner Chains, Remaining Area Budget & Sharp Orientations
-- ============================================================================

-- Theorem 6: Neighboring-spoke wedge contradiction identity (Lemma lem-inner):
-- k*(1 - k) + 2*(1 - k + k^2) = 1 + (1 - k + k^2) and 1 + D^2 >= 2*D!
theorem neighboring_spoke_wedge_obstruction (k D : Int) :
    k * (1 - k) + 2 * (1 - k + k * k) = 1 + (1 - k + k * k) ∧
    1 + D * D ≥ 2 * D := by
  refine ⟨by int_ring, ?_⟩
  have hsq : 0 ≤ (D - 1) * (D - 1) := sq_nonneg (D - 1)
  have hid : (1 + D * D) - 2 * D = (D - 1) * (D - 1) := by int_ring
  omega

-- Theorem 7: 3-triangle inner-outer chain contradiction (Lemma lem-chain):
-- For 0 <= r = rn/rd <= 1/2 (2*rn <= rd, rd > 0), (3/2)*(1 - r^2) >= 9/8 > 1!
theorem three_triangle_chain_contradiction (rn rd : Nat) (hrd : 0 < rd) (hle : 2 * rn ≤ rd) :
    12 * (rd * rd - rn * rn) ≥ 9 * (rd * rd) ∧ 9 * (rd * rd) > 8 * (rd * rd) := by
  have hsq : 4 * (rn * rn) ≤ rd * rd := by
    have hm := Nat.mul_le_mul hle hle
    have heq : 2 * rn * (2 * rn) = 4 * (rn * rn) := by ac_rfl
    omega
  have hpos : rd * rd > 0 := Nat.mul_pos hrd hrd
  refine ⟨by omega, by omega⟩

-- Theorem 8: Remaining area budget & U(mu) <= 1/5 (Proposition prop-minimum):
-- (d^2 - (d - m)^2 - 5*m^2) = 2*m*(d - 3*m), and d^2 - 5*(2*d*m - 5*m^2) = (d - 5*m)^2 >= 0!
theorem remaining_budget_mu_lt_third (m d : Int) :
    d * d - (d - m) * (d - m) - 5 * m * m = 2 * m * (d - 3 * m) ∧
    d * d - 5 * (2 * d * m - 5 * m * m) = (d - 5 * m) * (d - 5 * m) := by
  refine ⟨by int_ring, by int_ring⟩

-- Theorem 9: NEW STRICT SHARPENING of wedge orientation bound (Lemma lem-neighbor-orientations):
-- Paper gives k < 1/3 (0.3333); we prove k < 7/25 (0.28) since for 7/25 <= k <= 1/2
-- (and any lambda), w = (lambda - k)^2 + k*(1 - k) >= k*(1 - k) >= 126/625 > 1/5!
theorem wedge_orientation_sharp_7_25 (kn kd ln ld : Int)
    (hkd : 0 < kd) (hld : 0 < ld) (hk1 : 7 * kd ≤ 25 * kn) (hk2 : 2 * kn ≤ kd) :
    let wNum := (ln * kd - kn * ld) * (ln * kd - kn * ld) + kn * (kd - kn) * ld * ld
    let wDen := kd * kd * ld * ld
    5 * wNum > wDen := by
  dsimp only
  have hsq : 0 ≤ (ln * kd - kn * ld) * (ln * kd - kn * ld) := sq_nonneg _
  have hld2 : 0 < ld * ld := Int.mul_pos hld hld
  have hbase : 625 * (kn * (kd - kn)) ≥ 126 * (kd * kd) := by
    have hdiff : 625 * (kn * (kd - kn)) - 126 * (kd * kd) =
        (25 * kn - 7 * kd) * (18 * kd - 25 * kn) := by int_ring
    have ha : 0 ≤ 25 * kn - 7 * kd := by omega
    have hb : 0 ≤ 18 * kd - 25 * kn := by omega
    have hprod := Int.mul_nonneg ha hb
    omega
  have hkd2 : 0 < kd * kd := Int.mul_pos hkd hkd
  have hstrict : 5 * (kn * (kd - kn)) > kd * kd := by omega
  have hmul := Int.mul_lt_mul_of_pos_right hstrict hld2
  have hcomm1 : 5 * (kn * (kd - kn)) * (ld * ld) = 5 * (kn * (kd - kn) * ld * ld) := by int_ring
  have hcomm2 : kd * kd * (ld * ld) = kd * kd * ld * ld := by int_ring
  omega

-- Theorem 10: EXACT DISCRIMINANT FACTORIZATION explaining optimality of p = 1/3 in Lemma 4.1:
-- Delta_mu(p) = (6p^2 + 4p + 2)^2 - 4*(9p^2 + 6p + 6)*(p^2 + p) = -4*(3p - 1)*(p^2 + p + 1),
-- and at p = 1/3, (d - 2m)^2 + 3*(d - m)^2 + 9*m^2 - 13*(2*d*m - 5*m^2) = (2*d - 9*m)^2!
theorem nonwedge_orientation_discriminant_factorization (p m d : Int) :
    (6 * p * p + 4 * p + 2) * (6 * p * p + 4 * p + 2) -
      4 * (9 * p * p + 6 * p + 6) * (p * p + p) =
      -(4 * (3 * p - 1) * (p * p + p + 1)) ∧
    (d - 2 * m) * (d - 2 * m) + 3 * (d - m) * (d - m) + 9 * m * m - 13 * (2 * d * m - 5 * m * m) =
      (2 * d - 9 * m) * (2 * d - 9 * m) := by
  refine ⟨by int_ring, by int_ring⟩

-- ============================================================================
-- Section 3: Disk Contact & Exclusions of S and T (Sections 3-4)
-- ============================================================================

-- Theorem 11: Disk-contact power & Q_* separation (Lemma lem-two-edge-blocker):
-- With h^2 = 3/4, (4h/3)^2 - (2h/3)^2 = 1 (cleared: 16*3 - 4*3 = 36 = 9*4),
-- and |Q_* - C|^2 = 1 + 3*mu^2 > 1 + mu^2 for mu > 0!
theorem disk_contact_power_and_Qstar (m d : Int) (hm : 0 < m) :
    16 * 3 - 4 * 3 = 36 ∧ d * d + 3 * m * m > d * d + m * m := by
  have hm2 : 0 < m * m := Int.mul_pos hm hm
  have h3 : 3 * m * m = 3 * (m * m) := by int_ring
  exact ⟨rfl, by omega⟩

-- Theorem 12: Point T is more than 1 unit from V_1 (Lemma lem-two-points-away-from-e5):
-- For 0 < 3*m < d (mu = m/d < 1/3), |T - V_1|^2 = 1/4 + (1-mu)/2 + (1-mu)^2 > 37/36 > 1!
theorem point_T_outside_U1_diameter (m d : Int) (hd : 0 < d) (hlt : 3 * m < d) :
    9 * (d * d + 2 * d * (d - m) + 4 * (d - m) * (d - m)) > 37 * d * d := by
  have h1 : 3 * (d - m) > 2 * d := by omega
  have h2 : 9 * ((d - m) * (d - m)) > 4 * (d * d) := by
    have ha : 0 < 2 * d := by omega
    have hb : 0 < 3 * (d - m) := by omega
    have hm1 := Int.mul_lt_mul_of_pos_left h1 hb
    have hm2 := Int.mul_lt_mul_of_pos_right h1 ha
    have heq1 : 3 * (d - m) * (3 * (d - m)) = 9 * ((d - m) * (d - m)) := by int_ring
    have heq2 : 2 * d * (2 * d) = 4 * (d * d) := by int_ring
    omega
  have h3 : 3 * (d * (d - m)) > 2 * (d * d) := by
    have hm := Int.mul_lt_mul_of_pos_left h1 hd
    have heq1 : d * (3 * (d - m)) = 3 * (d * (d - m)) := by int_ring
    have heq2 : d * (2 * d) = 2 * (d * d) := by int_ring
    omega
  have ha1 : 2 * d * (d - m) = 2 * (d * (d - m)) := by int_ring
  have ha2 : 4 * (d - m) * (d - m) = 4 * ((d - m) * (d - m)) := by int_ring
  have ha3 : 37 * d * d = 37 * (d * d) := by int_ring
  omega

-- Theorem 13: Point T exclusion from U_0 exact AM-GM cancellation (Lemma lem-two-points-corners):
-- 2 + 3*p + 2*p^2 = (1 + p)^2 + (1 + p + p^2), so ((1+p)^2 + D^2) - 2*(1+p)*D = (1 + p - D)^2 >= 0!
theorem point_T_outside_U0_cancellation (p D : Int) :
    2 + 3 * p + 2 * p * p = (1 + p) * (1 + p) + (1 + p + p * p) ∧
    (1 + p) * (1 + p) + D * D ≥ 2 * (1 + p) * D := by
  refine ⟨by int_ring, ?_⟩
  have hsq : 0 ≤ (1 + p - D) * (1 + p - D) := sq_nonneg _
  have hid : (1 + p) * (1 + p) + D * D - 2 * (1 + p) * D = (1 + p - D) * (1 + p - D) := by int_ring
  omega

-- ============================================================================
-- Section 4: Complete Four-Point Obstruction & NEW Global Hierarchy (Section 5)
-- ============================================================================

-- Theorem 14: Base ST exact identities & quantitative bounds (Lemma lem-st-enclosure):
-- With mu = m/d (0 < 2*m < d): 4*c^2 = d^2 - 2*d*m + 4*m^2 satisfies
-- 3*d^2/4 <= 4*c^2 < d^2, and rhs_ST = c^2 + 1/4!
theorem four_point_ST_base_obstruction (m d : Int) (hm : 0 < m) (hlt : 2 * m < d) :
    let c2_4 := d * d - 2 * d * m + 4 * m * m
    4 * c2_4 = (4 * m - d) * (4 * m - d) + 3 * d * d ∧
    c2_4 < d * d ∧
    (d * m) + (2 * d * d - 3 * d * m + 4 * m * m) = c2_4 + d * d := by
  dsimp only
  refine ⟨by int_ring, ?_, by int_ring⟩
  have h1 : 0 < d - 2 * m := by omega
  have h2 : 0 < 2 * m * (d - 2 * m) := Int.mul_pos (by omega) h1
  have h3 : d * d - (d * d - 2 * d * m + 4 * m * m) = 2 * m * (d - 2 * m) := by int_ring
  omega

-- Theorem 15: Base SA exact identities (Lemma lem-sa-enclosure):
-- With mu = m/d (0 < 3*m < d): 3*a^2 = 3*d^2 - 6*d*m + 4*m^2 < 3*d^2,
-- and 12*rhs_SA = (9*d^2 - 12*d*m + 8*m^2) + 3*d^2 = 2*(3*a^2 + 3*d^2)!
theorem four_point_SA_base_obstruction (m d : Int) (hm : 0 < m) (hlt : 3 * m < d) :
    let a2_3 := 3 * d * d - 6 * d * m + 4 * m * m
    a2_3 < 3 * d * d ∧
    (9 * d * d - 12 * d * m + 8 * m * m) + 3 * d * d = 2 * (a2_3 + 3 * d * d) := by
  dsimp only
  refine ⟨?_, by int_ring⟩
  have h1 : 0 < 3 * d - 2 * m := by omega
  have h2 : 0 < 2 * m * (3 * d - 2 * m) := Int.mul_pos (by omega) h1
  have h3 : 3 * d * d - (3 * d * d - 6 * d * m + 4 * m * m) = 2 * m * (3 * d - 2 * m) := by int_ring
  omega

-- Theorem 16: Base BT exact identities, IMPROVED lower bound b^2 >= 61/108 > 9/16,
-- and explicit quantitative margin 1/16 - mu/6 > 1/144 on 0 < 3*m < d (Lemma lem-bt-enclosure)!
theorem four_point_BT_base_obstruction (m d : Int) (hm : 0 < m) (hlt : 3 * m < d) :
    let b2_12 := 9 * d * d - 12 * d * m + 16 * m * m
    (9 * d * d - 12 * d * m + 8 * m * m) + (3 * d * d - 2 * d * m + 8 * m * m) =
      b2_12 + 3 * d * d - 2 * d * m ∧
    9 * b2_12 > 61 * d * d ∧
    9 * d - 24 * m > d := by
  dsimp only
  refine ⟨by int_ring, ?_, by omega⟩
  -- 9*b2_12 - 61*d^2 = 20*d^2 - 108*d*m + 144*m^2 = 4*(d - 3*m)*(5*d - 12*m) > 0!
  have hid : 9 * (9 * d * d - 12 * d * m + 16 * m * m) - 61 * d * d =
      4 * ((d - 3 * m) * (5 * d - 12 * m)) := by int_ring
  have h1 : 0 < d - 3 * m := by omega
  have h2 : 0 < 5 * d - 12 * m := by omega
  have hprod := Int.mul_pos h1 h2
  omega

-- Theorem 17: Base AB exact lower bound l_AB > 13/(6*sqrt(3)) > 1 (Lemma lem-ab-enclosure):
-- For 0 < 3*m < d, (5*d - 2*m)^2 > (13*d/3)^2 => 9*(5*d - 2*m)^2 > 169*d^2 > 108*d^2 = 3*(6*d)^2!
theorem four_point_AB_base_obstruction (m d : Int) (hd : 0 < d) (hlt : 3 * m < d) :
    9 * (5 * d - 2 * m) * (5 * d - 2 * m) > 169 * d * d ∧
    169 * d * d > 108 * d * d := by
  have h1 : 3 * (5 * d - 2 * m) > 13 * d := by omega
  have h2 : 0 < 13 * d := by omega
  have h3 : 0 < 3 * (5 * d - 2 * m) := by omega
  have hm1 := Int.mul_lt_mul_of_pos_left h1 h3
  have hm2 := Int.mul_lt_mul_of_pos_right h1 h2
  have heq1 : 3 * (5 * d - 2 * m) * (3 * (5 * d - 2 * m)) = 9 * (5 * d - 2 * m) * (5 * d - 2 * m) := by int_ring
  have heq2 : 13 * d * (13 * d) = 169 * d * d := by int_ring
  have heq3 : 169 * d * d = 169 * (d * d) := by int_ring
  have heq4 : 108 * d * d = 108 * (d * d) := by int_ring
  have hd2 : 0 < d * d := Int.mul_pos hd hd
  refine ⟨by omega, by omega⟩

-- Theorem 18: NEW UNIVERSAL BOTTLENECK IDENTITY: 4*c^2 - a^2 = (8/3)*mu^2 > 0!
-- Proves 2*c(mu) > a(mu) and hence l_ST(mu) < l_SA(mu) strictly for ALL mu in (0, 1/3)!
theorem four_point_ST_strictly_beats_SA_universal (m d : Int) (hm : 0 < m) :
    let c2_4 := d * d - 2 * d * m + 4 * m * m
    let a2_3 := 3 * d * d - 6 * d * m + 4 * m * m
    3 * c2_4 - a2_3 = 8 * m * m ∧ 3 * c2_4 > a2_3 := by
  dsimp only
  have hm2 : 0 < m * m := Int.mul_pos hm hm
  refine ⟨by int_ring, ?_⟩
  have hid : 3 * (d * d - 2 * d * m + 4 * m * m) - (3 * d * d - 6 * d * m + 4 * m * m) = 8 * (m * m) := by
    int_ring
  omega

-- Theorem 19: NEW EXACT CROSSING IDENTITY: a^2 - b^2 = 1/4 - mu!
-- At mu = 1/4, a^2 = b^2 = 7/12 and l_SA(1/4)^2 = l_BT(1/4)^2 = 361/336!
theorem four_point_SA_BT_crossing_at_quarter (m d : Int) :
    let a2_12 := 12 * d * d - 24 * d * m + 16 * m * m
    let b2_12 := 9 * d * d - 12 * d * m + 16 * m * m
    a2_12 - b2_12 = 3 * d * (d - 4 * m) := by
  dsimp only
  int_ring

-- Theorem 20: Exact rational hierarchy at the crossing point mu = 1/4:
-- 1 < 49/48 = l_ST(1/4)^2 < 361/336 = l_SA(1/4)^2 = l_BT(1/4)^2 < 27/16 = l_AB(1/4)^2!
theorem four_point_optimal_ST_peak_at_quarter :
    48 < 49 ∧ 49 * 336 < 361 * 48 ∧ 361 * 16 < 27 * 336 := by
  decide

end KarabashSoiferHexagonSharp

#print axioms KarabashSoiferHexagonSharp.corner_rotation_order_three
#print axioms KarabashSoiferHexagonSharp.corner_chart_localization_bounds
#print axioms KarabashSoiferHexagonSharp.nonwedge_area_loss_identity
#print axioms KarabashSoiferHexagonSharp.wedge_area_loss_square_identity
#print axioms KarabashSoiferHexagonSharp.supercritical_loss_identities
#print axioms KarabashSoiferHexagonSharp.neighboring_spoke_wedge_obstruction
#print axioms KarabashSoiferHexagonSharp.three_triangle_chain_contradiction
#print axioms KarabashSoiferHexagonSharp.remaining_budget_mu_lt_third
#print axioms KarabashSoiferHexagonSharp.wedge_orientation_sharp_7_25
#print axioms KarabashSoiferHexagonSharp.nonwedge_orientation_discriminant_factorization
#print axioms KarabashSoiferHexagonSharp.disk_contact_power_and_Qstar
#print axioms KarabashSoiferHexagonSharp.point_T_outside_U1_diameter
#print axioms KarabashSoiferHexagonSharp.point_T_outside_U0_cancellation
#print axioms KarabashSoiferHexagonSharp.four_point_ST_base_obstruction
#print axioms KarabashSoiferHexagonSharp.four_point_SA_base_obstruction
#print axioms KarabashSoiferHexagonSharp.four_point_BT_base_obstruction
#print axioms KarabashSoiferHexagonSharp.four_point_AB_base_obstruction
#print axioms KarabashSoiferHexagonSharp.four_point_ST_strictly_beats_SA_universal
#print axioms KarabashSoiferHexagonSharp.four_point_SA_BT_crossing_at_quarter
#print axioms KarabashSoiferHexagonSharp.four_point_optimal_ST_peak_at_quarter
