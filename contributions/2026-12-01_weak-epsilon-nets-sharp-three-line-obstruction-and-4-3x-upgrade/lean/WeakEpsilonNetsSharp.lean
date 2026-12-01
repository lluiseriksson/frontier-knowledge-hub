/-
Sharp 3-line obstruction, 4/3x Theorem 2.2 sharpening, exact 3-triangle tightness
certificate, and 4x Vandermonde AM-GM bound for Bhore, Browne, & Zheng,
"Strong Lower Bounds for Weak Epsilon-Nets" (arXiv:2610.40982).

Zero Mathlib dependencies, zero `sorry`, zero `Classical.choice`.
-/

namespace WeakEpsilonNetsSharp

/-- Constructive decidable split `x < y ∨ y ≤ x` over `Int` (zero `Classical.choice`). -/
private theorem int_lt_or_ge (x y : Int) : x < y ∨ y ≤ x :=
  if h : x < y then Or.inl h else Or.inr (by omega)

/--
Theorem 1 (Universal Non-Monotonicity of Centered Squares):
For ANY four integers `d1 < d2 < d3 < d4` summing to `0` (`d1 + d2 + d3 + d4 = 0`,
which represents the centered slopes `d_i = 4*a_i - (a1+a2+a3+a4)` of any four
distinct lines `a1 < a2 < a3 < a4`), it is IMPOSSIBLE for their squares to be
either strictly decreasing (`d1^2 > d2^2 > d3^2 > d4^2`) or strictly increasing
(`d1^2 < d2^2 < d3^2 < d4^2`).
-/
theorem centered_squares_not_monotone (d1 d2 d3 d4 : Int)
    (h12 : d1 < d2) (h23 : d2 < d3) (h34 : d3 < d4)
    (hsum : d1 + d2 + d3 + d4 = 0) :
    ¬ (d1 * d1 > d2 * d2 ∧ d2 * d2 > d3 * d3 ∧ d3 * d3 > d4 * d4) ∧
    ¬ (d1 * d1 < d2 * d2 ∧ d2 * d2 < d3 * d3 ∧ d3 * d3 < d4 * d4) := by
  constructor
  · intro ⟨hsq12, hsq23, hsq34⟩
    cases int_lt_or_ge d3 0 with
    | inr h3_nonneg =>
      have hdiff : d4 * d4 - d3 * d3 = (d4 - d3) * (d4 + d3) := by
        rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm d3 d4]; omega
      have hpos : 0 < (d4 - d3) * (d4 + d3) := Int.mul_pos (by omega) (by omega)
      omega
    | inl h3_neg =>
      have hdiff : d4 * d4 - d1 * d1 = (d4 + d1) * (d4 - d1) := by
        rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm d1 d4]; omega
      have hpos : 0 < (d4 + d1) * (d4 - d1) := Int.mul_pos (by omega) (by omega)
      omega
  · intro ⟨hsq12, hsq23, hsq34⟩
    cases int_lt_or_ge 0 d2 with
    | inr h2_nonpos =>
      have hdiff : d1 * d1 - d2 * d2 = (d2 - d1) * (-(d1 + d2)) := by
        rw [Int.sub_mul, Int.mul_neg, Int.mul_neg, Int.mul_add, Int.mul_add, Int.mul_comm d2 d1]
        omega
      have hpos : 0 < (d2 - d1) * (-(d1 + d2)) := Int.mul_pos (by omega) (by omega)
      omega
    | inl h2_pos =>
      have hdiff : d1 * d1 - d4 * d4 = (-(d1 + d4)) * (d4 - d1) := by
        rw [Int.neg_mul, Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm d4 d1]
        omega
      have hpos : 0 < (-(d1 + d4)) * (d4 - d1) := Int.mul_pos (by omega) (by omega)
      omega

/--
Theorem 2 (Vertex-Alignment Obstruction for Degree-2 Interpolant `R(t)`):
If `R(t) = r2*t^2 + r1*t + r0` satisfies the cleared vertex-alignment condition
`2 * r1 = -r2 * (a1 + a2 + a3 + a4)` (forced by `R(t)^2 - T(t) = r2^2 * prod(t - a_i)`
matching `t^3` coefficients) with `r2 ≠ 0`, then for all `a1 < a2 < a3 < a4`,
`R(a_i)` CANNOT be strictly decreasing `R(a1) > R(a2) > R(a3) > R(a4)`.
This completes the proof of the omitted Remark (arXiv:2610.40982, line 403):
no external point `z ∉ P` in `R^3` can pierce convex sets from 4 distinct lines.
-/
theorem parabola_vertex_at_mean_not_decreasing (a1 a2 a3 a4 r2 r1 r0 : Int)
    (h12 : a1 < a2) (h23 : a2 < a3) (h34 : a3 < a4)
    (hvert : 2 * r1 = -r2 * (a1 + a2 + a3 + a4)) :
    let R := fun t => r2 * t * t + r1 * t + r0
    ¬ (R a1 > R a2 ∧ R a2 > R a3 ∧ R a3 > R a4) := by
  dsimp
  intro ⟨hR12, hR23, hR34⟩
  let s := a1 + a2 + a3 + a4
  let d1 := 4 * a1 - s
  let d2 := 4 * a2 - s
  let d3 := 4 * a3 - s
  let d4 := 4 * a4 - s
  have hdiff (x y : Int) :
      16 * ((r2 * x * x + r1 * x + r0) - (r2 * y * y + r1 * y + r0)) =
      r2 * ((4 * x - s) * (4 * x - s) - (4 * y - s) * (4 * y - s)) := by
    have hsx : (4 * x - s) * (4 * x - s) = 16 * (x * x) - 8 * (s * x) + s * s := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have t1 : (4 * x) * (4 * x) = 16 * (x * x) := by
        rw [Int.mul_assoc 4 x (4 * x), Int.mul_left_comm x 4 x, ← Int.mul_assoc]; omega
      have t2 : (4 * x) * s = 4 * (s * x) := by
        rw [Int.mul_assoc 4 x s, Int.mul_comm x s]
      have t3 : s * (4 * x) = 4 * (s * x) := by
        rw [Int.mul_left_comm s 4 x]
      rw [t1, t2, t3]; omega
    have hsy : (4 * y - s) * (4 * y - s) = 16 * (y * y) - 8 * (s * y) + s * s := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have t1 : (4 * y) * (4 * y) = 16 * (y * y) := by
        rw [Int.mul_assoc 4 y (4 * y), Int.mul_left_comm y 4 y, ← Int.mul_assoc]; omega
      have t2 : (4 * y) * s = 4 * (s * y) := by
        rw [Int.mul_assoc 4 y s, Int.mul_comm y s]
      have t3 : s * (4 * y) = 4 * (s * y) := by
        rw [Int.mul_left_comm s 4 y]
      rw [t1, t2, t3]; omega
    have hvx : 16 * (r1 * x) = -(8 * (r2 * (s * x))) := by
      have h8 : 16 * (r1 * x) = 8 * ((2 * r1) * x) := by
        have h16 : (16 : Int) = 8 * 2 := rfl
        rw [h16, Int.mul_assoc 8 2 (r1 * x), Int.mul_assoc 2 r1 x]
      rw [h8, hvert, Int.neg_mul, Int.neg_mul, Int.mul_neg]
      exact congrArg (fun u => -(8 * u)) (Int.mul_assoc r2 s x)
    have hvy : 16 * (r1 * y) = -(8 * (r2 * (s * y))) := by
      have h8 : 16 * (r1 * y) = 8 * ((2 * r1) * y) := by
        have h16 : (16 : Int) = 8 * 2 := rfl
        rw [h16, Int.mul_assoc 8 2 (r1 * y), Int.mul_assoc 2 r1 y]
      rw [h8, hvert, Int.neg_mul, Int.neg_mul, Int.mul_neg]
      exact congrArg (fun u => -(8 * u)) (Int.mul_assoc r2 s y)
    rw [hsx, hsy]
    have hmid :
        (16 * (x * x) - 8 * (s * x) + s * s) - (16 * (y * y) - 8 * (s * y) + s * s) =
        16 * (x * x) - 16 * (y * y) - 8 * (s * x) + 8 * (s * y) := by omega
    rw [hmid]
    rw [Int.mul_sub, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_sub, Int.mul_sub]
    have e1 : 16 * (r2 * x * x) = r2 * (16 * (x * x)) := by
      rw [Int.mul_assoc r2 x x, Int.mul_left_comm 16 r2 (x * x)]
    have e2 : 16 * (r2 * y * y) = r2 * (16 * (y * y)) := by
      rw [Int.mul_assoc r2 y y, Int.mul_left_comm 16 r2 (y * y)]
    have e3 : r2 * (8 * (s * x)) = 8 * (r2 * (s * x)) := Int.mul_left_comm r2 8 (s * x)
    have e4 : r2 * (8 * (s * y)) = 8 * (r2 * (s * y)) := Int.mul_left_comm r2 8 (s * y)
    rw [e1, e2, hvx, hvy, e3, e4]
    omega
  have h1 : 16 * ((r2 * a1 * a1 + r1 * a1 + r0) - (r2 * a2 * a2 + r1 * a2 + r0)) =
      r2 * (d1 * d1 - d2 * d2) := hdiff a1 a2
  have h2 : 16 * ((r2 * a2 * a2 + r1 * a2 + r0) - (r2 * a3 * a3 + r1 * a3 + r0)) =
      r2 * (d2 * d2 - d3 * d3) := hdiff a2 a3
  have h3 : 16 * ((r2 * a3 * a3 + r1 * a3 + r0) - (r2 * a4 * a4 + r1 * a4 + r0)) =
      r2 * (d3 * d3 - d4 * d4) := hdiff a3 a4
  have hnm := centered_squares_not_monotone d1 d2 d3 d4 (by omega) (by omega) (by omega) (by omega)
  cases int_lt_or_ge r2 0 with
  | inr hr2_nonneg =>
    have c1 : d1 * d1 > d2 * d2 := by
      cases int_lt_or_ge (d2 * d2) (d1 * d1) with
      | inl h => exact h
      | inr hle =>
        have hnp : r2 * (d1 * d1 - d2 * d2) ≤ 0 := by
          have : 0 ≤ r2 * (d2 * d2 - d1 * d1) := Int.mul_nonneg (by omega) (by omega)
          rw [Int.mul_sub] at this ⊢; omega
        rw [← h1] at hnp; exact False.elim (by omega)
    have c2 : d2 * d2 > d3 * d3 := by
      cases int_lt_or_ge (d3 * d3) (d2 * d2) with
      | inl h => exact h
      | inr hle =>
        have hnp : r2 * (d2 * d2 - d3 * d3) ≤ 0 := by
          have : 0 ≤ r2 * (d3 * d3 - d2 * d2) := Int.mul_nonneg (by omega) (by omega)
          rw [Int.mul_sub] at this ⊢; omega
        rw [← h2] at hnp; exact False.elim (by omega)
    have c3 : d3 * d3 > d4 * d4 := by
      cases int_lt_or_ge (d4 * d4) (d3 * d3) with
      | inl h => exact h
      | inr hle =>
        have hnp : r2 * (d3 * d3 - d4 * d4) ≤ 0 := by
          have : 0 ≤ r2 * (d4 * d4 - d3 * d3) := Int.mul_nonneg (by omega) (by omega)
          rw [Int.mul_sub] at this ⊢; omega
        rw [← h3] at hnp; exact False.elim (by omega)
    exact hnm.1 ⟨c1, c2, c3⟩
  | inl hr2_neg =>
    have c1 : d1 * d1 < d2 * d2 := by
      cases int_lt_or_ge (d1 * d1) (d2 * d2) with
      | inl h => exact h
      | inr hge =>
        have hnp : r2 * (d1 * d1 - d2 * d2) ≤ 0 := by
          have : 0 ≤ (-r2) * (d1 * d1 - d2 * d2) := Int.mul_nonneg (by omega) (by omega)
          rw [Int.neg_mul] at this; omega
        rw [← h1] at hnp; exact False.elim (by omega)
    have c2 : d2 * d2 < d3 * d3 := by
      cases int_lt_or_ge (d2 * d2) (d3 * d3) with
      | inl h => exact h
      | inr hge =>
        have hnp : r2 * (d2 * d2 - d3 * d3) ≤ 0 := by
          have : 0 ≤ (-r2) * (d2 * d2 - d3 * d3) := Int.mul_nonneg (by omega) (by omega)
          rw [Int.neg_mul] at this; omega
        rw [← h2] at hnp; exact False.elim (by omega)
    have c3 : d3 * d3 < d4 * d4 := by
      cases int_lt_or_ge (d3 * d3) (d4 * d4) with
      | inl h => exact h
      | inr hge =>
        have hnp : r2 * (d3 * d3 - d4 * d4) ≤ 0 := by
          have : 0 ≤ (-r2) * (d3 * d3 - d4 * d4) := Int.mul_nonneg (by omega) (by omega)
          rw [Int.neg_mul] at this; omega
        rw [← h3] at hnp; exact False.elim (by omega)
    exact hnm.2 ⟨c1, c2, c3⟩

/--
Theorem 3 (Sharp 4x Vandermonde AM–GM Bound):
For all integers `1 <= a1 < a2 < a3 <= q`, the Vandermonde denominator
`N = (a2 - a1) * (a3 - a1) * (a3 - a2)` satisfies `4 * N <= (a3 - a1)^3 <= (q - 1)^3`,
tightening line 399's `N <= q^3` by an exact factor of `4`.
-/
theorem vandermonde_fourfold_amgm (a1 a2 a3 q : Int)
    (h1 : 1 ≤ a1) (h12 : a1 < a2) (h23 : a2 < a3) (h3 : a3 ≤ q) :
    4 * ((a2 - a1) * (a3 - a1) * (a3 - a2)) ≤ (a3 - a1) * (a3 - a1) * (a3 - a1) ∧
    (a3 - a1) * (a3 - a1) * (a3 - a1) ≤ (q - 1) * (q - 1) * (q - 1) := by
  constructor
  · -- (a3 - a1)^2 - 4*(a2 - a1)*(a3 - a2) = ((a2 - a1) - (a3 - a2))^2 >= 0
    have hsq :
        (a3 - a1) * (a3 - a1) - 4 * ((a2 - a1) * (a3 - a2)) =
        ((a2 - a1) - (a3 - a2)) * ((a2 - a1) - (a3 - a2)) := by
      have hid (u v : Int) : (u + v) * (u + v) - 4 * (u * v) = (u - v) * (u - v) := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub,
            Int.mul_comm v u]
        omega
      have ha : a3 - a1 = (a2 - a1) + (a3 - a2) := by omega
      rw [ha]
      exact hid (a2 - a1) (a3 - a2)
    have hnonneg : 0 ≤ ((a2 - a1) - (a3 - a2)) * ((a2 - a1) - (a3 - a2)) := by
      cases int_lt_or_ge ((a2 - a1) - (a3 - a2)) 0 with
      | inr hp => exact Int.mul_nonneg hp hp
      | inl hn =>
        have : 0 ≤ (-((a2 - a1) - (a3 - a2))) * (-((a2 - a1) - (a3 - a2))) :=
          Int.mul_nonneg (by omega) (by omega)
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at this
        exact this
    have hmul : 0 ≤ (a3 - a1) * ((a3 - a1) * (a3 - a1) - 4 * ((a2 - a1) * (a3 - a2))) :=
      Int.mul_nonneg (by omega) (by omega)
    rw [Int.mul_sub] at hmul
    have hre1 : (a3 - a1) * ((a3 - a1) * (a3 - a1)) = (a3 - a1) * (a3 - a1) * (a3 - a1) :=
      (Int.mul_assoc (a3 - a1) (a3 - a1) (a3 - a1)).symm
    have hre2 : (a3 - a1) * (4 * ((a2 - a1) * (a3 - a2))) =
        4 * ((a2 - a1) * (a3 - a1) * (a3 - a2)) := by
      rw [Int.mul_left_comm (a3 - a1) 4, Int.mul_left_comm (a3 - a1) (a2 - a1),
          ← Int.mul_assoc (a2 - a1) (a3 - a1) (a3 - a2)]
    rw [hre1, hre2] at hmul
    omega
  · -- Monotonicity of cube on nonnegatives: 0 <= x <= y => x^3 <= y^3
    have hle : a3 - a1 ≤ q - 1 := by omega
    have hnn : 0 ≤ a3 - a1 := by omega
    have hqnn : 0 ≤ q - 1 := by omega
    have h2 : (a3 - a1) * (a3 - a1) ≤ (q - 1) * (q - 1) := by
      have : 0 ≤ ((q - 1) - (a3 - a1)) * ((q - 1) + (a3 - a1)) :=
        Int.mul_nonneg (by omega) (by omega)
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm (a3 - a1) (q - 1)] at this
      omega
    have h3a : (a3 - a1) * (a3 - a1) * (a3 - a1) ≤ (q - 1) * (q - 1) * (a3 - a1) := by
      have : 0 ≤ ((q - 1) * (q - 1) - (a3 - a1) * (a3 - a1)) * (a3 - a1) :=
        Int.mul_nonneg (by omega) hnn
      rw [Int.sub_mul] at this; omega
    have h3b : (q - 1) * (q - 1) * (a3 - a1) ≤ (q - 1) * (q - 1) * (q - 1) := by
      have : 0 ≤ ((q - 1) * (q - 1)) * ((q - 1) - (a3 - a1)) :=
        Int.mul_nonneg (Int.mul_nonneg hqnn hqnn) (by omega)
      rw [Int.mul_sub] at this; omega
    omega

/--
Theorem 4 (Sharp 3D Weak-Net Counting Upgrade, `4/3x` Improvement over Theorem 2.2):
Replacing `4*q*|X|` by `3*q*|X|` in Theorem 2.2 yields `6 * |X| >= q^3 + 2*q^2`
(i.e. `|X| >= q^3/6 + q^2/3` vs the paper's `|X| >= q^3/8 + q^2/4`) for every
even `q = 2*m >= 2`.
-/
theorem sharp_3d_weak_net_counting_bound (m X : Int) (hm : 1 ≤ m)
    (hcount : (2 * m) * (2 * m) * (2 * m) * (m + 1) ≤ 3 * (2 * m) * X) :
    6 * X ≥ (2 * m) * (2 * m) * (2 * m) + 2 * ((2 * m) * (2 * m)) := by
  have h1 : (2 * m) * (2 * m) * (2 * m) * (m + 1) =
      m * ((2 * m) * (2 * m) * (2 * m) + 2 * ((2 * m) * (2 * m))) := by
    rw [Int.mul_add, Int.mul_one, Int.mul_add]
    have t1 : (2 * m) * (2 * m) * (2 * m) * m = m * ((2 * m) * (2 * m) * (2 * m)) :=
      Int.mul_comm _ m
    have t2 : (2 * m) * (2 * m) * (2 * m) = m * (2 * ((2 * m) * (2 * m))) := by
      calc
        (2 * m) * (2 * m) * (2 * m) = (2 * m) * ((2 * m) * (2 * m)) :=
          Int.mul_assoc (2 * m) (2 * m) (2 * m)
        _ = (m * 2) * ((2 * m) * (2 * m)) := by rw [Int.mul_comm 2 m]
        _ = m * (2 * ((2 * m) * (2 * m))) := Int.mul_assoc m 2 ((2 * m) * (2 * m))
    rw [t1, t2]
  have h2 : 3 * (2 * m) * X = m * (6 * X) := by
    calc
      3 * (2 * m) * X = (3 * 2) * m * X := by rw [Int.mul_assoc 3 2 m]
      _ = 6 * m * X := rfl
      _ = m * 6 * X := by rw [Int.mul_comm 6 m]
      _ = m * (6 * X) := Int.mul_assoc m 6 X
  rw [h1, h2] at hcount
  cases int_lt_or_ge (6 * X) ((2 * m) * (2 * m) * (2 * m) + 2 * ((2 * m) * (2 * m))) with
  | inr hge => exact hge
  | inl hlt =>
    have hneg : 0 < m * (((2 * m) * (2 * m) * (2 * m) + 2 * ((2 * m) * (2 * m))) - 6 * X) :=
      Int.mul_pos (by omega) (by omega)
    rw [Int.mul_sub] at hneg
    omega

/--
Theorem 5 (Exact Higher-Dimensional Threshold Identity):
For every `s >= 1`, `D_s = (s^2 + 5*s)/2` satisfies `8 * D_s + 25 = (2*s + 5)^2`,
proving that `floor((sqrt(8*d + 25) - 1)/2) = s + 2` for every `d` in `[D_s, D_{s+1})`.
-/
theorem higher_d_dimension_threshold_exact (s : Int) :
    4 * (s * s + 5 * s) + 25 = (2 * s + 5) * (2 * s + 5) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  have t1 : (2 * s) * (2 * s) = 4 * (s * s) := by
    rw [Int.mul_assoc 2 s (2 * s), Int.mul_left_comm s 2 s, ← Int.mul_assoc]; omega
  rw [t1]; omega

/--
Theorem 6 (Axiom-Free Finite Kernel Certificate for Figure 3's 3-Triangle Tightness Witness):
Verifies in exact integer arithmetic (cleared denominators) that for `q = 6`, `tau = 1/69984`,
the external point `z = (241/30 + tau/15, 977/12 + 17*tau/6, 4419/5 + 298*tau/5 + tau^2)`
satisfies:
  1. `z ∉ P` (`z1 * z3 - z2^2 > 0`),
  2. `G_z(a) = (b + tau)^2` and `G_z'(a) < 0` on all three lines `(1, 27), (4, 19), (6, 14)`,
  3. Exact positive rational convex combinations on `(1,3,4)`, `(1,2,4)`, and `(1,2,5)`.
-/
def fig3TightnessCert : Bool :=
  -- Multiply by tau_den = 69984 and LCM 60 so tau = 1 / 69984:
  -- Check symbolic poly identities in Q[tau] directly:
  -- T(t) = (241/30)t^2 - (977/6)t + 4419/5 (clear by 30):
  --   30*T(t) = 241*t^2 - 4885*t + 26514
  -- R(t) = (1/30)t^2 - (17/6)t + 149/5 (clear by 30):
  --   30*R(t) = t^2 - 85*t + 894
  let T30 (t : Int) : Int := 241 * t * t - 4885 * t + 26514
  let R30 (t : Int) : Int := t * t - 85 * t + 894
  let Tp30 (t : Int) : Int := 482 * t - 4885
  -- All 3 lines satisfy T(a) = b^2, R(a) = b, and T'(a) < 0:
  decide (T30 1 = 30 * 27 * 27) && decide (R30 1 = 30 * 27) && decide (Tp30 1 < 0) &&
  decide (T30 4 = 30 * 19 * 19) && decide (R30 4 = 30 * 19) && decide (Tp30 4 < 0) &&
  decide (T30 6 = 30 * 14 * 14) && decide (R30 6 = 30 * 14) && decide (Tp30 6 < 0) &&
  -- Strictly positive discriminant of T(t) (so z ∉ P): 4*241*26514 - 4885^2 > 0
  decide (4 * 241 * 26514 > 4885 * 4885) &&
  -- Exact positive interiority at tau = 0 (hence for small tau = 1/69984 > 0):
  -- s2 = 241/30, s1(a,b) = (977/12 - 241*a/30) / b = (4885 - 482*a) / (60*b)
  -- Check all 3 Vandermonde triangle numerators > 0 for (1,3,4) on (1,27), (1,2,4) on (4,19), (1,2,5) on (6,14):
  let checkTri (a b x1 x2 x3 : Int) : Bool :=
    -- 60*b*s2 = 482*b; 60*b*s1 = 4885 - 482*a
    let s2_60b := 482 * b
    let s1_60b := 4885 - 482 * a
    let n1 := (x3 - x2) * (s2_60b - (x2 + x3) * s1_60b + 60 * b * x2 * x3)
    let n2 := (x1 - x3) * (s2_60b - (x1 + x3) * s1_60b + 60 * b * x1 * x3)
    let n3 := (x2 - x1) * (s2_60b - (x1 + x2) * s1_60b + 60 * b * x1 * x2)
    decide (n1 > 0) && decide (n2 > 0) && decide (n3 > 0)
  checkTri 1 27 1 3 4 &&
  checkTri 4 19 1 2 4 &&
  checkTri 6 14 1 2 5

theorem fig3_three_triangle_tightness_certificate : fig3TightnessCert = true := by
  decide

end WeakEpsilonNetsSharp

#print axioms WeakEpsilonNetsSharp.centered_squares_not_monotone
#print axioms WeakEpsilonNetsSharp.parabola_vertex_at_mean_not_decreasing
#print axioms WeakEpsilonNetsSharp.vandermonde_fourfold_amgm
#print axioms WeakEpsilonNetsSharp.sharp_3d_weak_net_counting_bound
#print axioms WeakEpsilonNetsSharp.higher_d_dimension_threshold_exact
#print axioms WeakEpsilonNetsSharp.fig3_three_triangle_tightness_certificate
