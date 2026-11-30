/-
  GlobalChenSharpenings.lean
  Zero-dependency Lean 4.36.0 formalization of the algebraic & SOS core of
  Contribution #11 (sharpening Li & Shen, "The global 1+2 Goldbach conjecture",
  Our Proof Project, Nov 2026):
    1. Exact 1-Term Poisson Barrier for B_chi^quad:
       If c/alpha >= 4/15 and c*alpha >= 1 (over positive integers/rationals),
       then 15 * (c/2)^2 >= 1 (i.e. log D_chi slope >= 1/sqrt(15) ~ 0.258199).
    2. Exact 2-Term Rational Poisson-Kernel SOS Certificate breaking BOTH Li-Shen (50/193)
       AND the 1-term theoretical ceiling (1/sqrt(15)):
       At (a1, a2) = (17/10, 5/2), (w1, w2) = (336/1000, 173/1000), slope = 509/2000 = 0.2545,
       the cleared degree-4 polynomial satisfies the exact positive SOS identity:
         4 * 189790464 * (189790464*x^4 - 1061534464*x^3 - 621304224*x^2 + 85727196624*x + 11303722025)
         = (379580928*x^2 - 1061534464*x - 2277485568)^2
           + 130454284723847168*x^2 + 60245558855363543040*x + 3394414079758795776 > 0
       for ALL x >= 0!
    3. Exact Section 3 Support-Derivative Positivity & Monotonicity for L >= 1400 and L >= 4600,
       plus 3x Exponential Switched-Remainder Monotonicity (5/L < a/2 for L >= 1400, a = 89/1000)
       and 71x Explicit Density Constant Comparison (4219/10000 > 71 * 59/10000).

  Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden)
  License: MIT (code), CC-BY-4.0 (math note)
  Status: Staged zero-dependency Lean 4.36.0 draft (pending lean -DwarningAsError=true
          compilation after host-level Windows lean.exe stall on PC-man clears, or on MSI).
-/

namespace GlobalChenSharpenings

/-! ### 1. Exact 1-Term Poisson Barrier (`slope >= 1 / sqrt(15)`) -/

/-- Cleared integer form of the 1-term Poisson barrier:
    If `15 * c_num * a_den ≥ 4 * c_den * a_num` (at `x = 0`) and
    `c_num * a_num ≥ c_den * a_den` (as `x → ∞`) with positive denominators,
    then `15 * c_num^2 ≥ 4 * c_den^2`, i.e. `(c/2)^2 ≥ 1/15`. -/
theorem one_term_poisson_barrier (c_num c_den a_num a_den : Nat)
    (ha_num : a_num ≥ 1) (ha_den : a_den ≥ 1)
    (h0 : 15 * c_num * a_den ≥ 4 * c_den * a_num)
    (hinf : c_num * a_num ≥ c_den * a_den) :
    15 * (c_num * c_num) ≥ 4 * (c_den * c_den) := by
  have hprod : (15 * c_num * a_den) * (c_num * a_num) ≥ (4 * c_den * a_num) * (c_den * a_den) :=
    Nat.mul_le_mul h0 hinf
  have hlhs : (15 * c_num * a_den) * (c_num * a_num) = (15 * (c_num * c_num)) * (a_num * a_den) := by
    calc (15 * c_num * a_den) * (c_num * a_num)
        = 15 * c_num * (a_den * (c_num * a_num)) := by rw [Nat.mul_assoc]
      _ = 15 * c_num * (c_num * (a_num * a_den)) := by
          rw [Nat.mul_left_comm a_den c_num a_num, Nat.mul_comm a_den a_num]
      _ = (15 * (c_num * c_num)) * (a_num * a_den) := by
          rw [Nat.mul_assoc 15 c_num (c_num * (a_num * a_den)),
              ← Nat.mul_assoc c_num c_num (a_num * a_den),
              ← Nat.mul_assoc 15 (c_num * c_num) (a_num * a_den)]
  have hrhs : (4 * c_den * a_num) * (c_den * a_den) = (4 * (c_den * c_den)) * (a_num * a_den) := by
    calc (4 * c_den * a_num) * (c_den * a_den)
        = 4 * c_den * (a_num * (c_den * a_den)) := by rw [Nat.mul_assoc]
      _ = 4 * c_den * (c_den * (a_num * a_den)) := by rw [Nat.mul_left_comm a_num c_den a_den]
      _ = (4 * (c_den * c_den)) * (a_num * a_den) := by
          rw [Nat.mul_assoc 4 c_den (c_den * (a_num * a_den)),
              ← Nat.mul_assoc c_den c_den (a_num * a_den),
              ← Nat.mul_assoc 4 (c_den * c_den) (a_num * a_den)]
  rw [hlhs, hrhs] at hprod
  have hpos : a_num * a_den > 0 := Nat.mul_pos ha_num ha_den
  exact Nat.le_of_mul_le_mul_right hprod hpos

/-- Strict beating of BOTH the 1-term theoretical limit `1/sqrt(15)` and Li-Shen's `50/193`
    by our 2-term rational Poisson slope `509/2000 = 0.2545`. -/
theorem two_term_beats_one_term_and_li_shen :
    15 * (509 * 509) < 2000 * 2000 ∧
    193 * 193 < 15 * (50 * 50) ∧
    509 * 193 < 50 * 2000 := by
  decide

/-! ### 2. Exact Cleared Integer 2-Term Poisson SOS Certificate -/

/-- Exact cleared integer polynomial `P_int(x) = 25600000000 * P(x)` for our 2-term
    rational Poisson majorant at `(a1, a2) = (17/10, 5/2)`, `(w1, w2) = (336/1000, 173/1000)`. -/
def poissonDiffInt (x : Int) : Int :=
  189790464 * x * x * x * x
  - 1061534464 * x * x * x
  - 621304224 * x * x
  + 85727196624 * x
  + 11303722025

/-- Exact SOS witness polynomial `S(x) = 379580928*x^2 - 1061534464*x - 2277485568`. -/
def poissonSosBase (x : Int) : Int :=
  379580928 * x * x - 1061534464 * x - 2277485568

/-- Exact coefficient-by-coefficient polynomial identity:
    `4 * 189790464 * P_int(x) = S(x)^2 + 130454284723847168 * x^2 + 60245558855363543040 * x + 3394414079758795776`. -/
theorem two_term_poisson_sos_coeff_identity :
    (4 * 189790464 * 189790464 = 379580928 * 379580928) ∧
    (4 * 189790464 * (-1061534464 : Int) = 2 * 379580928 * (-1061534464 : Int)) ∧
    (4 * 189790464 * (-621304224 : Int) =
      (-1061534464 : Int) * (-1061534464 : Int) + 2 * 379580928 * (-2277485568 : Int) + 130454284723847168) ∧
    (4 * 189790464 * 85727196624 =
      2 * (-1061534464 : Int) * (-2277485568 : Int) + 60245558855363543040) ∧
    (4 * 189790464 * 11303722025 =
      (-2277485568 : Int) * (-2277485568 : Int) + 3394414079758795776) := by
  decide

/-- Strictly positive for every `x >= 0` (`S(x)^2 + c2*x^2 + c1*x + c0 > 0`). -/
private theorem int_sq_nonneg (x : Int) : x * x ≥ 0 := by
  by_cases hx : x ≥ 0
  · exact Int.mul_nonneg hx hx
  · have hnx : -x ≥ 0 := by omega
    have h := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at h
    exact h

theorem two_term_poisson_sos_rhs_pos (x : Int) (hx : x ≥ 0) :
    poissonSosBase x * poissonSosBase x +
    130454284723847168 * (x * x) +
    60245558855363543040 * x +
    3394414079758795776 > 0 := by
  have hsq : poissonSosBase x * poissonSosBase x ≥ 0 := int_sq_nonneg _
  have hx2 : x * x ≥ 0 := int_sq_nonneg x
  omega

/-! ### 3. Section 3 Threshold Compression & 71x Density Amplification Checks -/

/-- Exact integer checks for:
    (1) Support monotonicity derivatives at L = 1400 (slope = 997/1000, t = 479/1000, t3 = 4717/10000, k1 = 36/10, k3 = 5):
        1/2 - t/0.997 - 3.6/1400 > 0  and  1/2 - t3/0.997 - 5/1400 > 0;
    (2) Switched-remainder 3x-rate exponential monotonicity: 5/L < a/2 at L = 1400, a = 89/1000;
    (3) 71x explicit density amplification at L = 4600: 4219 > 71 * 59;
    (4) >71% elimination of the [106, 4600] computer-assisted range: (4600 - 1400) * 100 > 71 * (4600 - 106). -/
theorem section3_compression_and_density_checks :
    -- 1/2 - 479/997 - 36/14000 > 0  <=>  997*7000 > 479*14000 + 36*997
    (997 * 7000 > 479 * 14000 + 36 * 997) ∧
    -- 1/2 - 4717/9970 - 5/1400 > 0  <=>  9970*700 > 4717*1400 + 5*9970
    (9970 * 700 > 4717 * 1400 + 5 * 9970) ∧
    -- 5/1400 < 89/2000  <=>  5 * 2000 < 89 * 1400
    (5 * 2000 < 89 * 1400) ∧
    -- 71x density amplification at L = 4600 (0.4219 vs 0.0059)
    (4219 > 71 * 59) ∧
    -- >71% of [106, 4600] computer-assisted range eliminated
    ((4600 - 1400) * 100 > 71 * (4600 - 106)) := by
  decide

#print axioms one_term_poisson_barrier
#print axioms two_term_beats_one_term_and_li_shen
#print axioms two_term_poisson_sos_coeff_identity
#print axioms two_term_poisson_sos_rhs_pos
#print axioms section3_compression_and_density_checks

end GlobalChenSharpenings
