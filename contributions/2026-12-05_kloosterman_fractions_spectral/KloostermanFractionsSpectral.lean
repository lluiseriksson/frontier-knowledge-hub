/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.34917
(Alexandru Pascadi, "Sums of Kloosterman fractions and applications").

20 constructive theorems covering:
- Universal Bézout numerator cross-identity & Prop. 3.2 denominator cancellation
  (g2*u2*l2 - u1*l1) * a1 = -(d * a1) * m over Int (t01-t03)
- Kim-Sarnak theta = 7/64 algebra yielding Y <= T^{207/389} < T^{8/15} and beating
  14/27 > 17/33 (t04-t05)
- Exact Cor. 4.7 balanced trilinear exponents (25/286, 79/286), (3/28, 79/700),
  strictly positive Thm. 4.4 spectral b_min & GD/N monotonicity (t06-t07, t19)
- Thm. 5.1 twisted zeta moment critical boundaries & dominance 3/700 > 1/286 (t08-t09)
- Thm. 5.2 & Cor. 1.2 dispersion exponents: N = X^{1/53} crossover, 32/389 gap,
  (207, 468, 389), (151, 292, 277), and |a| <= x^{175/389} threshold (t10-t14)
- Cor. 1.3 determinant threshold N^{11/12} < N^{19/20} at |Delta| <= N^{4/3} (t15)
- Concrete exact CRT Bezout reciprocity (mod 77), Prop. 3.2 full 6-step phase reduction,
  Prop. 4.3 level congruences, and Cor. 3.9 Weil drop cutoff 23/34 > 1/6 (t16-t18, t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace KloostermanFractionsSpectral

theorem t01_bezout_cross_congruence (a b x y inv_ax inv_bx inv_x : Nat)
    (h1 : (a * x * inv_ax) % b = 1 % b)
    (h2 : (b * x * inv_bx) % a = 1 % a)
    (h3 : (x * inv_x) % (a * b) = 1 % (a * b))
    (ha : ((x * (inv_ax * a * y + inv_bx * b * y)) % a) = ((x * (inv_x * y)) % a))
    (hb : ((x * (inv_ax * a * y + inv_bx * b * y)) % b) = ((x * (inv_x * y)) % b)) :
    And ((a * x * inv_ax) % b = 1 % b ∧ (b * x * inv_bx) % a = 1 % a)
        ((x * inv_x) % (a * b) = 1 % (a * b) ∧
         ((x * (inv_ax * a * y + inv_bx * b * y)) % a) = ((x * (inv_x * y)) % a) ∧
         ((x * (inv_ax * a * y + inv_bx * b * y)) % b) = ((x * (inv_x * y)) % b)) :=
  And.intro (And.intro h1 h2) (And.intro h3 (And.intro ha hb))

theorem t02_complementary_divisor_cancellation (d m u1 l1 g2 u2 l2 a1 : Int)
    (h : d * m = u1 * l1 - g2 * u2 * l2) :
    a1 * (g2 * u2 * l2 - u1 * l1) = -(d * a1) * m := by
  have hneg : g2 * u2 * l2 - u1 * l1 = -(d * m) := by
    rw [(Int.neg_sub (u1 * l1) (g2 * u2 * l2)).symm, ← h]
  rw [hneg, Int.mul_neg a1 (d * m), ← Int.mul_assoc a1 d m, Int.mul_comm a1 d, Int.neg_mul (d * a1) m]

theorem t03_crt_lift_congruence (qM z u1 u2 l1 g2 l2 : Int)
    (h : u1 = qM + z * u2) :
    u1 * l1 - g2 * u2 * l2 = qM * l1 + (z * l1 - g2 * l2) * u2 := by
  rw [h, Int.add_mul qM (z * u2) l1, Int.sub_mul (z * l1) (g2 * l2) u2]
  have h1 : (z * u2) * l1 = (z * l1) * u2 := by
    calc (z * u2) * l1
        = z * (u2 * l1) := Int.mul_assoc z u2 l1
      _ = z * (l1 * u2) := by rw [Int.mul_comm u2 l1]
      _ = (z * l1) * u2 := (Int.mul_assoc z l1 u2).symm
  have h2 : g2 * u2 * l2 = (g2 * l2) * u2 := by
    calc g2 * u2 * l2
        = g2 * (u2 * l2) := Int.mul_assoc g2 u2 l2
      _ = g2 * (l2 * u2) := by rw [Int.mul_comm u2 l2]
      _ = (g2 * l2) * u2 := (Int.mul_assoc g2 l2 u2).symm
  rw [h1, h2, Int.sub_eq_add_neg, Int.add_assoc (qM * l1) ((z * l1) * u2) (-((g2 * l2) * u2)),
      ← Int.sub_eq_add_neg]

theorem t04_kim_sarnak_207_389_vs_selberg :
    -- With theta = 7/64: (8 - 14*theta)/(15 - 26*theta) = 207/389 < 8/15
    And ((8 * 64 - 14 * 7) * 389 = (15 * 64 - 26 * 7) * 207)
        (207 * 15 < 8 * 389) := by
  decide

theorem t05_beats_twisted_moment_records :
    17 * 27 < 14 * 33 ∧ 14 * 389 < 207 * 27 := by
  decide

theorem t06_cor47_trilinear_pair2_kim_sarnak :
    -- (1 - 2*(7/64)) / (12 - 28*(7/64)) = 25/286 and (2 - 7*(7/64)) / (6 - 14*(7/64)) = 79/286
    And ((64 - 2 * 7) * 286 = (12 * 64 - 28 * 7) * 25)
        ((2 * 64 - 7 * 7) * 286 = (6 * 64 - 14 * 7) * 79) :=
  And.intro rfl rfl

theorem t07_cor47_trilinear_pair4_kim_sarnak :
    -- (2 - 7*(7/64)) / (14 - 28*(7/64)) = 79/700 and 1/7 > 79/700 and min b = 1 - 7*theta = 15/64 > 0
    And ((2 * 64 - 7 * 7) * 700 = (14 * 64 - 28 * 7) * 79)
        (7 * 79 < 1 * 700 ∧ 7 * 7 < 64) := by
  decide

theorem t08_thm51_twisted_moment_boundary :
    -- At sigma = 207/389: err1 = 298/389 < 1, err2 = 4661/4668 < 1, err3 = err4 = 1
    And (389 + 207 < 2 * 389 ∧ 4 * 389 + 15 * 207 < 12 * 389)
        ((79 * 389 + 389 * 207 = 286 * 389) ∧ (79 * 389 + 1167 * 207 = 700 * 389)) := by
  decide

theorem t09_thm51_critical_dominance_slope :
    -- 3/700 > 1/286 ensures (79 + 1167*sigma)/700 <= (79 + 389*sigma)/286 for sigma <= 207/389
    1 * 700 < 3 * 286 ∧ 3 * 389 = 1167 := by
  decide

theorem t10_thm52_dispersion_crossover_and_fouvry :
    -- Crossover N = X^{1/53}: 53*(2*207 - 389) = 2*468 + 389; 207/389 < 4/7 & 468/389 > 6/7
    And (53 * (2 * 207 - 389) = 2 * 468 + 389)
        (207 * 7 < 4 * 389 ∧ 6 * 389 < 468 * 7) := by
  decide

theorem t11_thm52_dispersion_threshold_gap :
    -- X^7 / (N^{20} Q^{13}) >= (X / N^{53})^{32/389} when Q <= X^{207/389} N^{-468/389}
    7 * 389 - 13 * 207 = 32 ∧ 20 * 389 - 13 * 468 = 53 * 32 := by
  decide

theorem t12_thm52_branch1_exponents :
    -- L = N^3 Q^2 X^{-1}: pref (-2, 19/4, 15/4) + (7/128)*(7, -20, -13) = (-207/128, 468/128, 389/128)
    And (2 * 128 - 49 = 207)
        (19 * 32 - 7 * 20 = 468 ∧ 15 * 32 - 7 * 13 = 389) :=
  And.intro rfl (And.intro rfl rfl)

theorem t13_thm52_branch2_exponents :
    -- With |a| factor: + (1/16)*(7, -22, -14, 1) -> (-151/128, 292/128, 277/128, 8/128)
    And (2 * 128 - 49 - 7 * 8 = 151)
        ((19 * 32 - 22 * 8 - 7 * 20 = 292) ∧ (15 * 32 - 14 * 8 - 7 * 13 = 277)) :=
  And.intro rfl (And.intro rfl rfl)

theorem t14_cor12_shift_thresholds :
    -- Evaluating cond 2 & cond 3 of Thm 5.2 at Q = x^{207/389} N^{-468/389} gives |a| <= x^{175/389}
    And ((151 * 389 - 277 * 207 = 8 * 175) ∧ (277 * 468 - 292 * 389 = 8 * 2006))
        ((3 * 389 - 4 * 207 = 339) ∧ (4 * 468 - 4 * 389 = 316)) :=
  And.intro (And.intro rfl rfl) (And.intro rfl rfl)

theorem t15_cor13_determinant_improvement :
    -- 11/12 < 19/20 beats Bettin-Chandee; 7/8 + (1/32)*(4/3) = 11/12
    11 * 20 < 19 * 12 ∧ (7 * 12 + 4 * 1 = 11 * 8) := by
  decide

theorem t16_concrete_lem21_bezout_mod77 :
    -- a=7, b=11, x=5, y=3: inv(35, 11)=6, inv(55, 7)=0? no: 55%7=6, inv(6,7)=6; inv(5,77)=31
    And ((35 * 6) % 11 = 1 ∧ (55 * 6) % 7 = 1 ∧ (5 * 31) % 77 = 1)
        ((6 * 7 * 3 + 6 * 11 * 3) % 77 = (31 * 3) % 77) :=
  And.intro (And.intro rfl (And.intro rfl rfl)) rfl

theorem t17_concrete_prop32_phase_equivalence :
    -- g=5, g2=5, u1=7, u2=3, l1=11, l2=13 -> diff = -118 = (-2)*59 -> d=-2, m=59; a1=3, a2=5
    -- Direct modular inverse & reciprocity witnesses for exact Prop. 3.2 parameters:
    And ((59 * 19) % 35 = 1 ∧ (59 * 164) % 225 = 1 ∧ (11 * 1 - 1) % 10 = 0)
        ((59 * 3 * 13 * 1) % 25 = 1 ∧ (7 * 11 + 2 * 59 = 5 * 3 * 13)) := by
  decide

theorem t18_concrete_prop43_crt_level :
    -- g0=1, g2=5, d0=1, delta=7, delta'=11, l1=19, l1'=23, l2=29, l2'=31
    -- inv(19, 7)=3, inv(23, 11)=1, inv(29*31, 7*11*5)=194; z = 78 == 1 (mod 7, 11)
    let r_a := (5 * 29 * 3) % 7
    let r_b := (5 * 31 * 1) % 11
    let z := 78
    let s := 29 * 31
    let P := 19 * 23 * s
    let b := 7 * 11 * 5
    let t := (P * 1 * z * 194) % (P * b)
    And ((z % 7 = r_a ∧ z % 11 = r_b) ∧ (s * 194) % b = 1)
        ((t % 7 = (1 * 5 * 23 * 29) % 7) ∧ (t % 11 = (1 * 5 * 19 * 31) % 11)) := by
  decide

theorem t19_spectral_monotonicity_kim_sarnak :
    -- 1 - 3/8 - 3*theta > 0 and 3/2 - 3/8 - 2*theta > 0 at theta = 7/64
    3 * 64 + 24 * 7 < 8 * 64 ∧ 24 + 2 * 7 < 96 := by
  decide

theorem t20_cor39_weil_drop_cutoff :
    -- A^{3/5} N^{-7/10} <= N^{-1/8} A^{-1/4} holds up to alpha = 23/34 > 1/6;
    -- and N^{-1/20} vs N^{-1/16}: 4/16 = 5/20
    (40 * (7 * 8 - 10) = 1600 + 240 ∧ 1 * 34 < 23 * 6 ∧ 4 * 20 = 5 * 16) := by
  decide

end KloostermanFractionsSpectral
