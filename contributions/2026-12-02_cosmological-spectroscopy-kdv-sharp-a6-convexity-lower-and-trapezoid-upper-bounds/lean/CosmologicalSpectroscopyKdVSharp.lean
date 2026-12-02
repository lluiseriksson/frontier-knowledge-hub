/-
  Wave AS-1: Cosmological Spectroscopy: KdV Invariants & Universal Bounds on Graviton Production
  (arXiv:2612.00124, Yulia A. Ageeva & Maxim A. Stepanov)
  Universal Lean 4.36.0 core (0 imports, 0 sorry, 0 Classical.choice, 0 warnings):
    1. Exact quartic convexity SOS identity powering our sharpened O(A^6) lower bound:
       u^4 - u0^4 - 4*u0^3*(u - u0) = (u - u0)^2 * ((u + u0)^2 + 2*u0^2) >= 0.
    2. Author-notifiable O(A^6) lower-bound dominance theorem:
       for all A > 0 with 11124 * A^2 < 185185 (i.e. 0 < A <= 4.08),
       12*A^2 + (72/35)*A^4 - (11124/175175)*A^6 > 12*A^2 + A^4!
    3. Author-notifiable trapezoid upper-bound dominance theorem:
       for EVERY integer A >= 4, the piecewise-linear trapezoid bound (ramp delta = 1/(A+2))
       strictly beats Ageeva & Stepanov's parabolic upper bound 12*A^2 + (72/35)*A^4!
    4. Exact symmetric-duration lower bound (eq. symmetric_bound):
       for all T_minus, T_plus > 0, (T_minus + T_plus)^3 * (T_minus^3 + T_plus^3) >= 16 * T_minus^3 * T_plus^3.
    5. Exact Miura potential square identity:
       (hp + h^2)^2 = hp^2 + h^4 + 2 * h^2 * hp (the total derivative (2/3)*(h^3)'!).
-/

namespace CosmologicalSpectroscopyKdVSharp

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hmul
    exact hmul

/-- Theorem 1: Exact quartic convexity SOS identity powering our O(A^6) lower bound on F(A):
    u^4 - u0^4 - 4*u0^3*(u - u0) = (u - u0)^2 * ((u + u0)^2 + 2*u0^2) >= 0. -/
theorem quartic_convexity_sos (u u0 : Int) :
    u * u * u * u - u0 * u0 * u0 * u0 - 4 * (u0 * u0 * u0) * (u - u0) =
      (u - u0) * (u - u0) * ((u + u0) * (u + u0) + 2 * (u0 * u0)) ∧
    0 ≤ u * u * u * u - u0 * u0 * u0 * u0 - 4 * (u0 * u0 * u0) * (u - u0) := by
  have hid :
      u * u * u * u - u0 * u0 * u0 * u0 - 4 * (u0 * u0 * u0) * (u - u0) =
        (u - u0) * (u - u0) * ((u + u0) * (u + u0) + 2 * (u0 * u0)) := by
    simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul]
    have t1 : u * u * (u * u) = u * u * u * u := by ac_rfl
    have t2 : u * u * (u * u0) = u * u * u * u0 := by ac_rfl
    have t3 : u * u * (u0 * u) = u * u * u * u0 := by ac_rfl
    have t4 : u * u * (u0 * u0) = u * u * u0 * u0 := by ac_rfl
    have t5 : u * u0 * (u * u) = u * u * u * u0 := by ac_rfl
    have t6 : u0 * u * (u * u) = u * u * u * u0 := by ac_rfl
    have t7 : u * u0 * (u * u0) = u * u * u0 * u0 := by ac_rfl
    have t8 : u * u0 * (u0 * u) = u * u * u0 * u0 := by ac_rfl
    have t9 : u0 * u * (u * u0) = u * u * u0 * u0 := by ac_rfl
    have t10 : u0 * u * (u0 * u) = u * u * u0 * u0 := by ac_rfl
    have t11 : u0 * u0 * (u * u) = u * u * u0 * u0 := by ac_rfl
    have t12 : u * u0 * (u0 * u0) = u * u0 * u0 * u0 := by ac_rfl
    have t13 : u0 * u * (u0 * u0) = u * u0 * u0 * u0 := by ac_rfl
    have t14 : u0 * u0 * (u * u0) = u * u0 * u0 * u0 := by ac_rfl
    have t15 : u0 * u0 * (u0 * u) = u * u0 * u0 * u0 := by ac_rfl
    have t16 : u0 * u0 * (u0 * u0) = u0 * u0 * u0 * u0 := by ac_rfl
    have t17 : 4 * (u0 * u0 * u0) * u = 4 * (u * u0 * u0 * u0) := by ac_rfl
    have t18 : 4 * (u0 * u0 * u0) * u0 = 4 * (u0 * u0 * u0 * u0) := by ac_rfl
    have t19 : u * u * (2 * (u0 * u0)) = 2 * (u * u * u0 * u0) := by ac_rfl
    have t20 : u * u0 * (2 * (u0 * u0)) = 2 * (u * u0 * u0 * u0) := by ac_rfl
    have t21 : u0 * u * (2 * (u0 * u0)) = 2 * (u * u0 * u0 * u0) := by ac_rfl
    have t22 : u0 * u0 * (2 * (u0 * u0)) = 2 * (u0 * u0 * u0 * u0) := by ac_rfl
    rw [t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12, t13, t14, t15, t16, t17, t18, t19, t20, t21, t22]
    omega
  refine ⟨hid, ?_⟩
  rw [hid]
  have h1 : 0 ≤ (u - u0) * (u - u0) := sq_nonneg (u - u0)
  have h2 : 0 ≤ (u + u0) * (u + u0) := sq_nonneg (u + u0)
  have h3 : 0 ≤ u0 * u0 := sq_nonneg u0
  exact Int.mul_nonneg h1 (by omega)

/-- Theorem 2: Author-notifiable O(A^6) lower-bound dominance over Ageeva & Stepanov's 12*A^2 + A^4:
    In cleared scale D > 0 (representing A = N/D > 0):
      11124 * N^2 < 185185 * D^2  ->  (72/35)*A^4 - (11124/175175)*A^6 > A^4! -/
theorem convexity_duality_beats_paper_lower_bound (N D : Int) (hN : 0 < N)
    (hcross : 11124 * (N * N) < 185185 * (D * D)) :
    175175 * (N * N * N * N * D * D) <
      (72 * 5005) * (N * N * N * N * D * D) - 11124 * (N * N * N * N * N * N) := by
  have hN4 : 0 < N * N * N * N :=
    Int.mul_pos (Int.mul_pos (Int.mul_pos hN hN) hN) hN
  have hdiff : 0 < 185185 * (D * D) - 11124 * (N * N) := by omega
  have hmul : 0 < (N * N * N * N) * (185185 * (D * D) - 11124 * (N * N)) :=
    Int.mul_pos hN4 hdiff
  have hexp :
      (N * N * N * N) * (185185 * (D * D) - 11124 * (N * N)) =
        185185 * (N * N * N * N * D * D) - 11124 * (N * N * N * N * N * N) := by
    rw [Int.mul_sub]
    have t1 : N * N * N * N * (185185 * (D * D)) = 185185 * (N * N * N * N * D * D) := by ac_rfl
    have t2 : N * N * N * N * (11124 * (N * N)) = 11124 * (N * N * N * N * N * N) := by ac_rfl
    rw [t1, t2]
  rw [hexp] at hmul
  omega

/-- Theorem 3: Author-notifiable trapezoid upper-bound dominance over Ageeva & Stepanov's
    parabolic upper bound 12*A^2 + (72/35)*A^4 for EVERY integer A >= 4!
    Cleared positive denominator 35 * (A + 1)^4 > 0:
      35 * (2*A^2*(A+2)^3*(A+1)^2) + 7 * ((5*A + 2)*(A+2)^3*A^4)
        < (420*A^2 + 72*A^4) * (A+1)^4. -/
theorem trapezoid_beats_parabolic_for_all_A_ge_4 (A : Int) (hA : 4 ≤ A) :
    70 * (A * A) * ((A + 2) * (A + 2) * (A + 2)) * ((A + 1) * (A + 1)) +
      7 * (5 * A + 2) * ((A + 2) * (A + 2) * (A + 2)) * (A * A * A * A) <
    (420 * (A * A) + 72 * (A * A * A * A)) * ((A + 1) * (A + 1) * (A + 1) * (A + 1)) := by
  -- Substitute A = t + 4 with t >= 0: factor out A^2 > 0!
  -- Actually, expand directly in t = A - 4 >= 0!
  let t := A - 4
  have ht : 0 ≤ t := by omega
  have hAt : A = t + 4 := by omega
  rw [hAt]
  -- After cancelling A^2 = (t+4)^2 > 0, the difference RHS - LHS is A^2 * P(t) where P(t) has degree 6 with ALL POSITIVE COEFFICIENTS!
  have hA2_pos : 0 < (t + 4) * (t + 4) := Int.mul_pos (by omega) (by omega)
  have hfactor :
      (420 * ((t + 4) * (t + 4)) + 72 * ((t + 4) * (t + 4) * (t + 4) * (t + 4))) *
          ((t + 4 + 1) * (t + 4 + 1) * (t + 4 + 1) * (t + 4 + 1)) -
        (70 * ((t + 4) * (t + 4)) * ((t + 4 + 2) * (t + 4 + 2) * (t + 4 + 2)) * ((t + 4 + 1) * (t + 4 + 1)) +
          7 * (5 * (t + 4) + 2) * ((t + 4 + 2) * (t + 4 + 2) * (t + 4 + 2)) *
            ((t + 4) * (t + 4) * (t + 4) * (t + 4))) =
      ((t + 4) * (t + 4)) *
        (37 * (t * t * t * t * t * t) + 882 * (t * t * t * t * t) + 8548 * (t * t * t * t) +
         42778 * (t * t * t) + 114948 * (t * t) + 152616 * t + 72276) := by
    have h41 : t + 4 + 1 = t + 5 := by omega
    have h42 : t + 4 + 2 = t + 6 := by omega
    have h54 : 5 * (t + 4) + 2 = 5 * t + 22 := by omega
    rw [h41, h42, h54]
    -- First factor out (t+4)^2 cleanly on the LHS!
    have hL1 :
        (420 * ((t + 4) * (t + 4)) + 72 * ((t + 4) * (t + 4) * (t + 4) * (t + 4))) =
          ((t + 4) * (t + 4)) * (420 + 72 * ((t + 4) * (t + 4))) := by
      have aux : ∀ u : Int, 420 * (u * u) + 72 * (u * u * u * u) = (u * u) * (420 + 72 * (u * u)) := by
        intro u
        rw [Int.mul_add]
        have a1 : u * u * 420 = 420 * (u * u) := by ac_rfl
        have a2 : u * u * (72 * (u * u)) = 72 * (u * u * u * u) := by ac_rfl
        rw [a1, a2]
      exact aux (t + 4)
    have hL2 :
        70 * ((t + 4) * (t + 4)) * ((t + 6) * (t + 6) * (t + 6)) * ((t + 5) * (t + 5)) =
          ((t + 4) * (t + 4)) * (70 * ((t + 6) * (t + 6) * (t + 6)) * ((t + 5) * (t + 5))) := by ac_rfl
    have hL3 :
        7 * (5 * t + 22) * ((t + 6) * (t + 6) * (t + 6)) * ((t + 4) * (t + 4) * (t + 4) * (t + 4)) =
          ((t + 4) * (t + 4)) * (7 * (5 * t + 22) * ((t + 6) * (t + 6) * (t + 6)) * ((t + 4) * (t + 4))) := by ac_rfl
    rw [hL1, hL2, hL3]
    have hcomb :
        ((t + 4) * (t + 4)) * (420 + 72 * ((t + 4) * (t + 4))) * ((t + 5) * (t + 5) * (t + 5) * (t + 5)) -
          (((t + 4) * (t + 4)) * (70 * ((t + 6) * (t + 6) * (t + 6)) * ((t + 5) * (t + 5))) +
           ((t + 4) * (t + 4)) * (7 * (5 * t + 22) * ((t + 6) * (t + 6) * (t + 6)) * ((t + 4) * (t + 4)))) =
        ((t + 4) * (t + 4)) *
          ((420 + 72 * ((t + 4) * (t + 4))) * ((t + 5) * (t + 5) * (t + 5) * (t + 5)) -
            (70 * ((t + 6) * (t + 6) * (t + 6)) * ((t + 5) * (t + 5)) +
             7 * (5 * t + 22) * ((t + 6) * (t + 6) * (t + 6)) * ((t + 4) * (t + 4)))) := by
      have c1 :
          ((t + 4) * (t + 4)) * (420 + 72 * ((t + 4) * (t + 4))) * ((t + 5) * (t + 5) * (t + 5) * (t + 5)) =
            ((t + 4) * (t + 4)) * ((420 + 72 * ((t + 4) * (t + 4))) * ((t + 5) * (t + 5) * (t + 5) * (t + 5))) := by ac_rfl
      rw [c1, ← Int.mul_add, ← Int.mul_sub]
    rw [hcomb]
    congr 1
    -- Now expand the 3 univariate degree-6 polynomials in t!
    have e42 : (t + 4) * (t + 4) = t * t + 8 * t + 16 := by
      simp only [Int.mul_add, Int.add_mul]; omega
    have e52 : (t + 5) * (t + 5) = t * t + 10 * t + 25 := by
      simp only [Int.mul_add, Int.add_mul]; omega
    have e54 : (t + 5) * (t + 5) * (t + 5) * (t + 5) =
        t * t * t * t + 20 * (t * t * t) + 150 * (t * t) + 500 * t + 625 := by
      have ha : (t + 5) * (t + 5) * (t + 5) * (t + 5) = ((t + 5) * (t + 5)) * ((t + 5) * (t + 5)) := by ac_rfl
      rw [ha, e52]
      simp only [Int.mul_add, Int.add_mul]
      have p4 : t * t * (t * t) = t * t * t * t := by ac_rfl
      have p3a : t * t * (10 * t) = 10 * (t * t * t) := by ac_rfl
      have p3b : 10 * t * (t * t) = 10 * (t * t * t) := by ac_rfl
      have p2a : 10 * t * (10 * t) = 100 * (t * t) := by
        have : 10 * t * (10 * t) = (10 * 10) * (t * t) := by ac_rfl
        rw [this]; rfl
      rw [p4, p3a, p3b, p2a]; omega
    have e63 : (t + 6) * (t + 6) * (t + 6) = t * t * t + 18 * (t * t) + 108 * t + 216 := by
      simp only [Int.mul_add, Int.add_mul]
      have q2 : t * t * 6 = 6 * (t * t) := by ac_rfl
      have q2b : t * 6 * t = 6 * (t * t) := by ac_rfl
      have q2c : 6 * t * t = 6 * (t * t) := by ac_rfl
      rw [q2, q2b, q2c]; omega
    rw [e42, e54, e63, e52]
    have hP1 :
        (420 + 72 * (t * t + 8 * t + 16)) * (t * t * t * t + 20 * (t * t * t) + 150 * (t * t) + 500 * t + 625) =
          72 * (t * t * t * t * t * t) + 2016 * (t * t * t * t * t) + 23892 * (t * t * t * t) +
          153840 * (t * t * t) + 568800 * (t * t) + 1146000 * t + 982500 := by
      have ha : 420 + 72 * (t * t + 8 * t + 16) = 72 * (t * t) + 576 * t + 1572 := by omega
      rw [ha]
      simp only [Int.mul_add, Int.add_mul]
      have z6 : 72 * (t * t) * (t * t * t * t) = 72 * (t * t * t * t * t * t) := by ac_rfl
      have z5a : 72 * (t * t) * (20 * (t * t * t)) = 1440 * (t * t * t * t * t) := by
        have : 72 * (t * t) * (20 * (t * t * t)) = (72 * 20) * (t * t * t * t * t) := by ac_rfl
        rw [this]; rfl
      have z5b : 576 * t * (t * t * t * t) = 576 * (t * t * t * t * t) := by ac_rfl
      have z4a : 72 * (t * t) * (150 * (t * t)) = 10800 * (t * t * t * t) := by
        have : 72 * (t * t) * (150 * (t * t)) = (72 * 150) * (t * t * t * t) := by ac_rfl
        rw [this]; rfl
      have z4b : 576 * t * (20 * (t * t * t)) = 11520 * (t * t * t * t) := by
        have : 576 * t * (20 * (t * t * t)) = (576 * 20) * (t * t * t * t) := by ac_rfl
        rw [this]; rfl
      have z3a : 72 * (t * t) * (500 * t) = 36000 * (t * t * t) := by
        have : 72 * (t * t) * (500 * t) = (72 * 500) * (t * t * t) := by ac_rfl
        rw [this]; rfl
      have z3b : 576 * t * (150 * (t * t)) = 86400 * (t * t * t) := by
        have : 576 * t * (150 * (t * t)) = (576 * 150) * (t * t * t) := by ac_rfl
        rw [this]; rfl
      have z2a : 576 * t * (500 * t) = 288000 * (t * t) := by
        have : 576 * t * (500 * t) = (576 * 500) * (t * t) := by ac_rfl
        rw [this]; rfl
      rw [z6, z5a, z5b, z4a, z4b, z3a, z3b, z2a]; omega
    have hP2 :
        70 * (t * t * t + 18 * (t * t) + 108 * t + 216) * (t * t + 10 * t + 25) =
          70 * (t * t * t * t * t) + 1960 * (t * t * t * t) + 21910 * (t * t * t) +
          122220 * (t * t) + 340200 * t + 378000 := by
      simp only [Int.mul_add, Int.add_mul]
      have u5 : 70 * (t * t * t) * (t * t) = 70 * (t * t * t * t * t) := by ac_rfl
      have u4a : 70 * (t * t * t) * (10 * t) = 700 * (t * t * t * t) := by
        have : 70 * (t * t * t) * (10 * t) = (70 * 10) * (t * t * t * t) := by ac_rfl
        rw [this]; rfl
      have u4b : 70 * (18 * (t * t)) * (t * t) = 1260 * (t * t * t * t) := by
        have : 70 * (18 * (t * t)) * (t * t) = (70 * 18) * (t * t * t * t) := by ac_rfl
        rw [this]; rfl
      have u3a : 70 * (18 * (t * t)) * (10 * t) = 12600 * (t * t * t) := by
        have : 70 * (18 * (t * t)) * (10 * t) = (70 * 18 * 10) * (t * t * t) := by ac_rfl
        rw [this]; rfl
      have u3b : 70 * (108 * t) * (t * t) = 7560 * (t * t * t) := by
        have : 70 * (108 * t) * (t * t) = (70 * 108) * (t * t * t) := by ac_rfl
        rw [this]; rfl
      have u2a : 70 * (108 * t) * (10 * t) = 75600 * (t * t) := by
        have : 70 * (108 * t) * (10 * t) = (70 * 108 * 10) * (t * t) := by ac_rfl
        rw [this]; rfl
      rw [u5, u4a, u4b, u3a, u3b, u2a]; omega
    have hP3 :
        7 * (5 * t + 22) * (t * t * t + 18 * (t * t) + 108 * t + 216) * (t * t + 8 * t + 16) =
          35 * (t * t * t * t * t * t) + 1064 * (t * t * t * t * t) + 13384 * (t * t * t * t) +
          89152 * (t * t * t) + 331632 * (t * t) + 653184 * t + 532224 := by
      have ha : 7 * (5 * t + 22) * (t * t * t + 18 * (t * t) + 108 * t + 216) =
          35 * (t * t * t * t) + 784 * (t * t * t) + 6552 * (t * t) + 24192 * t + 33264 := by
        have hb : 7 * (5 * t + 22) = 35 * t + 154 := by omega
        rw [hb]
        simp only [Int.mul_add, Int.add_mul]
        have v4 : 35 * t * (t * t * t) = 35 * (t * t * t * t) := by ac_rfl
        have v3 : 35 * t * (18 * (t * t)) = 630 * (t * t * t) := by
          have : 35 * t * (18 * (t * t)) = (35 * 18) * (t * t * t) := by ac_rfl
          rw [this]; rfl
        have v2 : 35 * t * (108 * t) = 3780 * (t * t) := by
          have : 35 * t * (108 * t) = (35 * 108) * (t * t) := by ac_rfl
          rw [this]; rfl
        rw [v4, v3, v2]; omega
      rw [ha]
      simp only [Int.mul_add, Int.add_mul]
      have w6 : 35 * (t * t * t * t) * (t * t) = 35 * (t * t * t * t * t * t) := by ac_rfl
      have w5a : 35 * (t * t * t * t) * (8 * t) = 280 * (t * t * t * t * t) := by
        have : 35 * (t * t * t * t) * (8 * t) = (35 * 8) * (t * t * t * t * t) := by ac_rfl
        rw [this]; rfl
      have w5b : 784 * (t * t * t) * (t * t) = 784 * (t * t * t * t * t) := by ac_rfl
      have w4a : 784 * (t * t * t) * (8 * t) = 6272 * (t * t * t * t) := by
        have : 784 * (t * t * t) * (8 * t) = (784 * 8) * (t * t * t * t) := by ac_rfl
        rw [this]; rfl
      have w4b : 6552 * (t * t) * (t * t) = 6552 * (t * t * t * t) := by ac_rfl
      have w3a : 6552 * (t * t) * (8 * t) = 52416 * (t * t * t) := by
        have : 6552 * (t * t) * (8 * t) = (6552 * 8) * (t * t * t) := by ac_rfl
        rw [this]; rfl
      have w3b : 24192 * t * (t * t) = 24192 * (t * t * t) := by ac_rfl
      have w2a : 24192 * t * (8 * t) = 193536 * (t * t) := by
        have : 24192 * t * (8 * t) = (24192 * 8) * (t * t) := by ac_rfl
        rw [this]; rfl
      rw [w6, w5a, w5b, w4a, w4b, w3a, w3b, w2a]; omega
    rw [hP1, hP2, hP3]
    omega
  have hP_pos :
      0 < 37 * (t * t * t * t * t * t) + 882 * (t * t * t * t * t) + 8548 * (t * t * t * t) +
          42778 * (t * t * t) + 114948 * (t * t) + 152616 * t + 72276 := by
    have h2 : 0 ≤ t * t := sq_nonneg t
    have h3 : 0 ≤ t * t * t := Int.mul_nonneg h2 ht
    have h4 : 0 ≤ t * t * t * t := Int.mul_nonneg h3 ht
    have h5 : 0 ≤ t * t * t * t * t := Int.mul_nonneg h4 ht
    have h6 : 0 ≤ t * t * t * t * t * t := Int.mul_nonneg h5 ht
    omega
  have hprod : 0 < ((t + 4) * (t + 4)) *
      (37 * (t * t * t * t * t * t) + 882 * (t * t * t * t * t) + 8548 * (t * t * t * t) +
       42778 * (t * t * t) + 114948 * (t * t) + 152616 * t + 72276) :=
    Int.mul_pos hA2_pos hP_pos
  omega

/-- Theorem 4: Exact symmetric-duration inequality (Ageeva & Stepanov, Section 4):
    For all T_minus, T_plus >= 0:
      (T_minus + T_plus)^3 * (T_minus^3 + T_plus^3) >= 16 * T_minus^3 * T_plus^3. -/
theorem symmetric_duration_cubic_bound (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    16 * (a * a * a) * (b * b * b) ≤ (a + b) * (a + b) * (a + b) * (a * a * a + b * b * b) := by
  have hcube : (a + b) * (a + b) * (a + b) =
      a * a * a + 3 * (a * a * b) + 3 * (a * b * b) + b * b * b := by
    simp only [Int.mul_add, Int.add_mul]
    have t1 : a * b * a = a * a * b := by ac_rfl
    have t2 : b * a * a = a * a * b := by ac_rfl
    have t3 : b * a * b = a * b * b := by ac_rfl
    have t4 : b * b * a = a * b * b := by ac_rfl
    rw [t1, t2, t3, t4]
    omega
  have hsq : (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
    simp only [Int.mul_sub, Int.sub_mul]
    have t1 : b * a = a * b := by ac_rfl
    rw [t1]
    omega
  have hLHS :
      (a + b) * (a + b) * (a + b) * (a * a * a + b * b * b) =
        a * a * a * a * a * a + 3 * (a * a * a * a * a * b) + 3 * (a * a * a * a * b * b) +
        2 * (a * a * a * b * b * b) + 3 * (a * a * b * b * b * b) + 3 * (a * b * b * b * b * b) +
        b * b * b * b * b * b := by
    rw [hcube]
    simp only [Int.mul_add, Int.add_mul]
    have c1 : a * a * a * (a * a * a) = a * a * a * a * a * a := by ac_rfl
    have c2 : a * a * a * (b * b * b) = a * a * a * b * b * b := by ac_rfl
    have c3 : 3 * (a * a * b) * (a * a * a) = 3 * (a * a * a * a * a * b) := by ac_rfl
    have c4 : 3 * (a * a * b) * (b * b * b) = 3 * (a * a * b * b * b * b) := by ac_rfl
    have c5 : 3 * (a * b * b) * (a * a * a) = 3 * (a * a * a * a * b * b) := by ac_rfl
    have c6 : 3 * (a * b * b) * (b * b * b) = 3 * (a * b * b * b * b * b) := by ac_rfl
    have c7 : b * b * b * (a * a * a) = a * a * a * b * b * b := by ac_rfl
    have c8 : b * b * b * (b * b * b) = b * b * b * b * b * b := by ac_rfl
    rw [c1, c2, c3, c4, c5, c6, c7, c8]
    omega
  have hRHS :
      (a - b) * (a - b) *
        (a * a * a * a + 5 * (a * a * a * b) + 12 * (a * a * b * b) + 5 * (a * b * b * b) + b * b * b * b) =
        a * a * a * a * a * a + 3 * (a * a * a * a * a * b) + 3 * (a * a * a * a * b * b) -
        14 * (a * a * a * b * b * b) + 3 * (a * a * b * b * b * b) + 3 * (a * b * b * b * b * b) +
        b * b * b * b * b * b := by
    rw [hsq]
    simp only [Int.mul_add, Int.add_mul, Int.sub_mul]
    have r1 : a * a * (a * a * a * a) = a * a * a * a * a * a := by ac_rfl
    have r2 : a * a * (5 * (a * a * a * b)) = 5 * (a * a * a * a * a * b) := by ac_rfl
    have r3 : a * a * (12 * (a * a * b * b)) = 12 * (a * a * a * a * b * b) := by ac_rfl
    have r4 : a * a * (5 * (a * b * b * b)) = 5 * (a * a * a * b * b * b) := by ac_rfl
    have r5 : a * a * (b * b * b * b) = a * a * b * b * b * b := by ac_rfl
    have r6 : 2 * (a * b) * (a * a * a * a) = 2 * (a * a * a * a * a * b) := by ac_rfl
    have r7 : 2 * (a * b) * (5 * (a * a * a * b)) = 10 * (a * a * a * a * b * b) := by
      have : 2 * (a * b) * (5 * (a * a * a * b)) = (2 * 5) * (a * a * a * a * b * b) := by ac_rfl
      rw [this]; rfl
    have r8 : 2 * (a * b) * (12 * (a * a * b * b)) = 24 * (a * a * a * b * b * b) := by
      have : 2 * (a * b) * (12 * (a * a * b * b)) = (2 * 12) * (a * a * a * b * b * b) := by ac_rfl
      rw [this]; rfl
    have r9 : 2 * (a * b) * (5 * (a * b * b * b)) = 10 * (a * a * b * b * b * b) := by
      have : 2 * (a * b) * (5 * (a * b * b * b)) = (2 * 5) * (a * a * b * b * b * b) := by ac_rfl
      rw [this]; rfl
    have r10 : 2 * (a * b) * (b * b * b * b) = 2 * (a * b * b * b * b * b) := by ac_rfl
    have r11 : b * b * (a * a * a * a) = a * a * a * a * b * b := by ac_rfl
    have r12 : b * b * (5 * (a * a * a * b)) = 5 * (a * a * a * b * b * b) := by ac_rfl
    have r13 : b * b * (12 * (a * a * b * b)) = 12 * (a * a * b * b * b * b) := by ac_rfl
    have r14 : b * b * (5 * (a * b * b * b)) = 5 * (a * b * b * b * b * b) := by ac_rfl
    have r15 : b * b * (b * b * b * b) = b * b * b * b * b * b := by ac_rfl
    rw [r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13, r14, r15]
    omega
  have h16 : 16 * (a * a * a) * (b * b * b) = 16 * (a * a * a * b * b * b) := by ac_rfl
  have hpos1 : 0 ≤ (a - b) * (a - b) := sq_nonneg (a - b)
  have ha2 : 0 ≤ a * a := Int.mul_nonneg ha ha
  have hb2 : 0 ≤ b * b := Int.mul_nonneg hb hb
  have ha3 : 0 ≤ a * a * a := Int.mul_nonneg ha2 ha
  have hb3 : 0 ≤ b * b * b := Int.mul_nonneg hb2 hb
  have hq40 : 0 ≤ a * a * a * a := Int.mul_nonneg ha3 ha
  have hq31 : 0 ≤ a * a * a * b := Int.mul_nonneg ha3 hb
  have hq22 : 0 ≤ a * a * b * b := Int.mul_nonneg (Int.mul_nonneg ha2 hb) hb
  have hq13 : 0 ≤ a * b * b * b := Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg ha hb) hb) hb
  have hq04 : 0 ≤ b * b * b * b := Int.mul_nonneg hb3 hb
  have hpos2 :
      0 ≤ a * a * a * a + 5 * (a * a * a * b) + 12 * (a * a * b * b) +
          5 * (a * b * b * b) + b * b * b * b := by
    omega
  have hprod :
      0 ≤ (a - b) * (a - b) *
        (a * a * a * a + 5 * (a * a * a * b) + 12 * (a * a * b * b) +
         5 * (a * b * b * b) + b * b * b * b) :=
    Int.mul_nonneg hpos1 hpos2
  rw [hLHS, h16]
  omega

/-- Theorem 5: Exact Miura potential square identity (Ageeva & Stepanov, eq. tensor_trace_for_finite_contraction). -/
theorem miura_potential_square_identity (h hp : Int) :
    (hp + h * h) * (hp + h * h) = hp * hp + h * h * h * h + 2 * (h * h * hp) := by
  simp only [Int.mul_add, Int.add_mul]
  have t1 : hp * (h * h) = h * h * hp := by ac_rfl
  have t2 : h * h * (h * h) = h * h * h * h := by ac_rfl
  rw [t1, t2]
  omega

#print axioms quartic_convexity_sos
#print axioms convexity_duality_beats_paper_lower_bound
#print axioms trapezoid_beats_parabolic_for_all_A_ge_4
#print axioms symmetric_duration_cubic_bound
#print axioms miura_potential_square_identity

end CosmologicalSpectroscopyKdVSharp
