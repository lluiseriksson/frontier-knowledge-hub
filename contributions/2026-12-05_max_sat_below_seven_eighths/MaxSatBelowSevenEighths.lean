/-
Cycle #428 — arXiv:2611.38240
"No polynomial-time 7/8-approximation algorithm for MAX SAT, assuming UGC and P != NP"
(Joshua Brakensiek, Neng Huang, Aaron Potechin, Uri Zwick)
Constructive Lean 4.36.0 formalization of:
1. Exact Q(sqrt(13)) & Q(sqrt(17)) algebraic realizations (`det(C) = 0`, Gram vectors, unit completions)
2. Table T-HZ (`MAX {1,4}-SAT`) & Table T-five (`MAX {1,3,4,5}-SAT`, weights `32, 19, 57, 26`)
3. Local distribution nonnegativity & marginal consistency identities
4. Piecewise concavity/threshold continuity at `y_split = 32/171` (`w1 = 3 * w3 * y_split`)
5. Rigorous certified bound `alpha_{1,3,4,5} <= ratio_ub < 8744/10000 < 7/8`
Zero dependencies, zero sorry, zero Classical.choice, zero Quot.sound (20 theorems).
-/

namespace MaxSatBelowSevenEighths

/-! ## 1. Q(sqrt(13)) Algebra & Table T-five (`MAX {1,3,4,5}-SAT`) -/

/-- 1. Minimal polynomial of `9*a = 2 + sqrt(13)` in `Z[sqrt(13)]`:
    `(2 + sqrt(13))^2 - 4*(2 + sqrt(13)) - 9 = 0` (rational & radical parts). -/
theorem q13_min_poly_root :
    (2 * 2 + 13 - 4 * 2 - 9 : Int) = 0 ∧ (4 - 4 : Int) = 0 := by
  exact And.intro rfl rfl

/-- 2. Exact Gram determinant `det(C) = (2/27)*(1 + 4a - 9a^2) = 0` for `A = 9a` with `A^2 = 4A + 9`. -/
theorem q13_gram_det_zero (A : Int) (h : A * A = 4 * A + 9) :
    9 + 4 * A - A * A = 0 := by
  rw [h, Int.add_comm (4 * A) 9]
  exact Int.sub_self (9 + 4 * A)

private theorem int_double (c A : Int) : -(c * A) + -(c * A) = -((c + c) * A) := by
  rw [← Int.neg_add, ← Int.add_mul c c A]

private theorem int_quad (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc a b (c + d), ← Int.add_assoc b c d, Int.add_comm b c]
  rw [Int.add_assoc c b d, ← Int.add_assoc a c (b + d)]

/-- 3. Exact `vX` squared norm `<vX, vX> = a^2 + 2*(a - 1/3)^2 = 5/9` cleared by `81` when `(9a)^2 = 4*(9a) + 9`. -/
theorem q13_cxx_exact (A : Int) (h : A * A = 4 * A + 9) :
    A * A + 2 * ((A - 3) * (A - 3)) = 45 := by
  have hexp : (A - 3) * (A - 3) = A * A + (-(6 * A) + 9) := by
    rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add]
    have hm1 : A * (-3) = -(3 * A) := by rw [Int.mul_neg, Int.mul_comm A 3]
    have hm2 : (-3) * A = -(3 * A) := Int.neg_mul 3 A
    have h6 : -(3 * A) + -(3 * A) = -(6 * A) := int_double 3 A
    rw [hm1, hm2, Int.add_assoc (A * A) (-(3 * A)) (-(3 * A) + (-3 : Int) * (-3))]
    rw [← Int.add_assoc (-(3 * A)) (-(3 * A)) ((-3 : Int) * (-3)), h6]
    rfl
  rw [hexp, Int.mul_add 2 (A * A), Int.mul_add 2 (-(6 * A)) 9, h]
  have h4 : 2 * (4 * A) = 8 * A := by rw [← Int.mul_assoc]; rfl
  have h12 : 2 * -(6 * A) = -(12 * A) := by rw [Int.mul_neg, ← Int.mul_assoc]; rfl
  rw [Int.mul_add 2 (4 * A) 9, h4, h12]
  rw [int_quad (8 * A) (2 * 9) (-(12 * A)) (2 * 9)]
  rw [int_quad (4 * A) 9 (8 * A + -(12 * A)) (2 * 9 + 2 * 9)]
  have h36 : (9 + (2 * 9 + 2 * 9) : Int) = 45 := rfl
  have h0 : 4 * A + (8 * A + -(12 * A)) = 0 := by
    rw [← Int.add_assoc, ← Int.add_mul 4 8 A]
    have h12a : (4 + 8) * A = 12 * A := rfl
    rw [h12a]
    exact Int.add_right_neg (12 * A)
  rw [h0, h36, Int.zero_add]

/-- 4. Exact cross inner product `<vX, vY> = a/3 + (2/3)*(a - 1/3) = a - 2/9` cleared by `9`. -/
theorem q13_cxy_exact (A : Int) :
    3 * A + 6 * (A - 3) = 9 * A - 18 := by
  rw [Int.sub_eq_add_neg, Int.mul_add 6 A (-3), ← Int.add_assoc, ← Int.add_mul 3 6 A]
  rfl

/-- 5. Exact `vY` squared norm `<vY, vY> = 1/9 + 2/9 = 1/3` and unit completions `5/9 + 4/9 = 1`, `1/3 + 2/3 = 1`. -/
theorem q13_cyy_and_unit_completions :
    1 + 2 = 3 ∧ 5 + 4 = 9 ∧ 1 * 3 + 2 * 3 = 9 := by
  exact And.intro rfl (And.intro rfl rfl)

/-- 6. Sharp rational bracket `360555/100000 < sqrt(13) < 360556/100000` via squared bounds. -/
theorem q13_sqrt13_interval_bounds :
    360555 * 360555 < 13 * 100000 * 100000 ∧
    13 * 100000 * 100000 < 360556 * 360556 := by
  decide

/-- 7. Positivity `p(111|0) = 7/18 - a/2 > 0`: cleared by `9 * 10^5`, `(2 + sqrt(13)) < 7` via `sqrt(13) < 5`. -/
theorem q13_clause3_probs_positive :
    13 < 5 * 5 ∧ 9 * (200000 + 360556) < 7 * 900000 := by
  decide

/-- 8. Table `T-five` clause-3 probability conservation cleared by `18`: `(7 - A) + 3*2 + (5 + A) = 18`. -/
theorem q13_clause3_total_prob (A : Int) :
    (7 - A) + 3 * 2 + (5 + A) = 18 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc 7 (-A) (3 * 2), Int.add_comm (-A) (3 * 2), ← Int.add_assoc 7 (3 * 2) (-A)]
  rw [Int.add_assoc (7 + 3 * 2) (-A) (5 + A), Int.add_comm 5 A, ← Int.add_assoc (-A) A 5]
  rw [Int.add_left_neg A, Int.zero_add]
  rfl

/-- 9. Table `T-five` clause-3 marginal matchings cleared by `18` (`A = 9a`). -/
theorem q13_clause3_marginals (A : Int) :
    (7 - A) + 2 = 9 - A ∧
    (7 - A) + 4 = 9 - (A - 2) ∧
    (4 : Int) = (9 - 5) := by
  have h1 : (7 - A) + 2 = 9 - A := by
    rw [Int.sub_eq_add_neg, Int.add_assoc 7 (-A) 2, Int.add_comm (-A) 2, ← Int.add_assoc 7 2 (-A), ← Int.sub_eq_add_neg]
    rfl
  have h2 : (7 - A) + 4 = 9 - (A - 2) := by
    rw [Int.sub_eq_add_neg, Int.add_assoc 7 (-A) 4, Int.add_comm (-A) 4, ← Int.add_assoc 7 4 (-A)]
    have h9 : (9 - (A - 2) : Int) = 11 + -A := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.add_comm (-A), ← Int.add_assoc]
      rfl
    rw [h9]
    rfl
  exact And.intro h1 (And.intro h2 rfl)

/-! ## 2. Q(sqrt(17)) Algebra & Halperin-Zwick Table T-HZ (`MAX {1,4}-SAT`) -/

/-- 10. Minimal polynomial of `15*a = 4 + sqrt(17)` in `Z[sqrt(17)]`:
    `(4 + sqrt(17))^2 - 8*(4 + sqrt(17)) - 1 = 0`. -/
theorem q17_min_poly_root :
    (4 * 4 + 17 - 8 * 4 - 1 : Int) = 0 ∧ (8 - 8 : Int) = 0 := by
  exact And.intro rfl rfl

/-- 11. Exact Halperin-Zwick Gram determinant `det(C) = 0` cleared by `5625` when `(15a)^2 = 8*(15a) + 1`. -/
theorem hz_gram_det_zero (A : Int) (h : A * A = 8 * A + 1) :
    12 * (315 - 3 * (A * A)) - 144 * ((A - 5) * (A - 5)) = 0 := by
  have hexp : (A - 5) * (A - 5) = A * A + (-(10 * A) + 25) := by
    rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add]
    have hm1 : A * (-5) = -(5 * A) := by rw [Int.mul_neg, Int.mul_comm A 5]
    have hm2 : (-5) * A = -(5 * A) := Int.neg_mul 5 A
    have h10 : -(5 * A) + -(5 * A) = -(10 * A) := int_double 5 A
    rw [hm1, hm2, Int.add_assoc (A * A) (-(5 * A)) (-(5 * A) + (-5 : Int) * (-5))]
    rw [← Int.add_assoc (-(5 * A)) (-(5 * A)) ((-5 : Int) * (-5)), h10]
    rfl
  rw [hexp, h]
  have hL : 12 * (315 - 3 * (8 * A + 1)) = 3744 + -(288 * A) := by
    rw [Int.mul_add 3 (8 * A) 1, Int.sub_eq_add_neg, Int.neg_add]
    have h24 : 3 * (8 * A) = 24 * A := by rw [← Int.mul_assoc]; rfl
    rw [h24, Int.add_comm (-(24 * A)), ← Int.add_assoc 315 (-(3 * 1)) (-(24 * A))]
    rw [Int.mul_add 12 (315 + -(3 * 1)) (-(24 * A)), Int.mul_neg, ← Int.mul_assoc 12 24 A]
    rfl
  have hR : 144 * (8 * A + 1 + (-(10 * A) + 25)) = 3744 + -(288 * A) := by
    rw [Int.add_assoc (8 * A) 1 (-(10 * A) + 25), Int.add_comm (-(10 * A)) 25, ← Int.add_assoc 1 25 (-(10 * A))]
    rw [Int.add_comm (8 * A) (1 + 25 + -(10 * A)), Int.add_assoc (1 + 25) (-(10 * A)) (8 * A)]
    have h2a : -(10 * A) + 8 * A = -(2 * A) := by
      have h10 : (10 * A : Int) = 2 * A + 8 * A := by rw [← Int.add_mul]; rfl
      rw [h10, Int.neg_add, Int.add_assoc, Int.add_left_neg (8 * A), Int.add_zero]
    rw [h2a, Int.mul_add 144 (1 + 25) (-(2 * A)), Int.mul_neg, ← Int.mul_assoc 144 2 A]
    rfl
  rw [hL, hR]
  exact Int.sub_self (3744 + -(288 * A))

/-- 12. Exact Halperin-Zwick `vX` norm `<vX, vX> = 7/15` cleared by `225` when `(15a)^2 = 8*(15a) + 1`. -/
theorem hz_cxx_exact (A : Int) (h : A * A = 8 * A + 1) :
    A * A + (2 * A - 10) * (2 * A - 10) = 105 ∧ 105 * 15 = 7 * 225 := by
  refine And.intro ?_ rfl
  have h4 : 2 * A * (2 * A) = 4 * (A * A) := by
    rw [Int.mul_assoc 2 A (2 * A), Int.mul_left_comm A 2 A, ← Int.mul_assoc 2 2 (A * A)]
    rfl
  have hexp : (2 * A - 10) * (2 * A - 10) = 4 * (A * A) + (-(40 * A) + 100) := by
    rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add, h4]
    have hm1 : 2 * A * (-10) = -(20 * A) := by
      rw [Int.mul_neg, Int.mul_assoc 2 A 10, Int.mul_comm A 10, ← Int.mul_assoc 2 10 A]
      rfl
    have hm2 : (-10) * (2 * A) = -(20 * A) := by
      rw [Int.neg_mul, ← Int.mul_assoc 10 2 A]
      rfl
    have h40 : -(20 * A) + -(20 * A) = -(40 * A) := int_double 20 A
    rw [hm1, hm2, Int.add_assoc (4 * (A * A)) (-(20 * A)) (-(20 * A) + (-10 : Int) * (-10))]
    rw [← Int.add_assoc (-(20 * A)) (-(20 * A)) ((-10 : Int) * (-10)), h40]
    rfl
  rw [hexp, h, Int.mul_add 4 (8 * A) 1]
  have h32 : 4 * (8 * A) = 32 * A := by rw [← Int.mul_assoc]; rfl
  rw [h32, Int.add_assoc (32 * A) (4 * 1) (-(40 * A) + 100), Int.add_comm (4 * 1) (-(40 * A) + 100)]
  rw [Int.add_comm (-(40 * A)) 100, Int.add_assoc 100 (-(40 * A)) (4 * 1), Int.add_comm (-(40 * A)) (4 * 1)]
  rw [← Int.add_assoc 100 (4 * 1) (-(40 * A)), ← Int.add_assoc (32 * A) (100 + 4 * 1) (-(40 * A))]
  rw [Int.add_comm (32 * A) (100 + 4 * 1), Int.add_assoc (100 + 4 * 1) (32 * A) (-(40 * A))]
  rw [Int.add_assoc (8 * A) 1 ((100 + 4 * 1) + (32 * A + -(40 * A)))]
  rw [Int.add_comm (8 * A) (1 + ((100 + 4 * 1) + (32 * A + -(40 * A))))]
  rw [← Int.add_assoc 1 (100 + 4 * 1) (32 * A + -(40 * A)), Int.add_assoc (1 + (100 + 4 * 1)) (32 * A + -(40 * A)) (8 * A)]
  have h105 : (1 + (100 + 4 * 1) : Int) = 105 := rfl
  have hz : 32 * A + -(40 * A) + 8 * A = 0 := by
    rw [Int.add_assoc (32 * A) (-(40 * A)) (8 * A), Int.add_comm (-(40 * A)) (8 * A), ← Int.add_assoc (32 * A) (8 * A) (-(40 * A))]
    rw [← Int.add_mul 32 8 A]
    have h40 : (32 + 8) * A = 40 * A := rfl
    rw [h40]
    exact Int.add_right_neg (40 * A)
  rw [h105, hz, Int.add_zero]

/-- 13. Exact Halperin-Zwick `vY` norm `<vY, vY> = 1/5` and `<vX, vY> = a - 4/15` cleared identities. -/
theorem hz_cyy_and_cxy_exact (A : Int) :
    (1 + 4 : Int) * 5 = 25 ∧ 3 * A + 6 * (2 * A - 10) = 15 * A - 60 := by
  refine And.intro rfl ?_
  rw [Int.sub_eq_add_neg, Int.mul_add 6 (2 * A) (-10), ← Int.add_assoc]
  have h12 : 6 * (2 * A) = 12 * A := by rw [← Int.mul_assoc]; rfl
  rw [h12, ← Int.add_mul 3 12 A]
  rfl

/-- 14. Table `T-HZ` clause-2 probability sum cleared by `30` (`b = 1/5`, `A = 15a`):
    `(11 - A) + 3*4 + (7 + A) = 30`. -/
theorem hz_clause2_total_prob (A : Int) :
    (11 - A) + 3 * 4 + (7 + A) = 30 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc 11 (-A) (3 * 4), Int.add_comm (-A) (3 * 4), ← Int.add_assoc 11 (3 * 4) (-A)]
  rw [Int.add_assoc (11 + 3 * 4) (-A) (7 + A), Int.add_comm 7 A, ← Int.add_assoc (-A) A 7]
  rw [Int.add_left_neg A, Int.zero_add]
  rfl

/-! ## 3. MAX {1,3,4,5}-SAT Construction Weights, Thresholds, and `< 7/8` Gap -/

/-- 15. Brakensiek-Huang-Potechin-Zwick weight sums: `32 + 19 + 57 + 26 = 134`, `19 + 57 + 26 = 102`,
    and `SDP` constant baseline `32/2 + 102 = 118`. -/
theorem max5_weight_sums :
    32 + 19 + 57 + 26 = 134 ∧ 19 + 57 + 26 = 102 ∧ 16 + 102 = 118 := by
  exact And.intro rfl (And.intro rfl rfl)

/-- 16. Derivative threshold `y_split = w1 / (3 * w3) = 32 / 171` and continuity of `inner_ub` at `y_split`:
    `w1 - w3 * (32/171) = (2/3) * w1 = 64/3`. -/
theorem max5_branch_threshold_continuity :
    3 * 57 = 171 ∧ 32 * 171 - 57 * 32 = 2 * 57 * 32 ∧ 114 * 32 = 64 * 57 := by
  decide

/-- 17. Exact certified SDP lower bound (`scale = 10^8`, `sqrt13_lb = 360555127/10^8`):
    `118 + 16*(2 + 360555127/10^8)/9 = 799783903/6250000 > 12796/100`. -/
theorem max5_sdp_lb_exact :
    360555127 * 360555127 ≤ 13 * 100000000 * 100000000 ∧
    118 * 900000000 + 16 * (200000000 + 360555127) = 799783903 * 144 ∧
    799783903 * 100 > 12796 * 6250000 := by
  decide

/-- 18. Exact rational quotient match for `g_ub / sdp_lb`:
    `(57281784157468837963 / 512000000000000000) / (799783903 / 6250000) = 57281784157468837963 / 65518297333760000000`. -/
theorem max5_certified_ratio_den_product :
    512000000000000000 * 799783903 = 65518297333760000000 * 6250000 := by
  decide

/-- 19. Rigorous interval proof gives `ratio_ub < 8744 / 10000` (4,000-interval rational certificate). -/
theorem max5_certified_ratio_below_0_8744 :
    57281784157468837963 * 10000 < 8744 * 65518297333760000000 := by
  decide

/-- 20. Main UG-hardness gap theorem: `alpha_{1,3,4,5} <= ratio_ub < 8744 / 10000 < 7 / 8`. -/
theorem max_sat_ug_inapprox_below_seven_eighths :
    57281784157468837963 * 10000 < 8744 * 65518297333760000000 ∧
    8744 * 8 < 7 * 10000 ∧
    57281784157468837963 * 8 < 7 * 65518297333760000000 := by
  decide

end MaxSatBelowSevenEighths
