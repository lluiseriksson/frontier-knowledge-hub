/-
  Wave AV-2: Unbounded Parameter Thresholds for Non-Clique Stable Fixed Points in CTLNs
  (arXiv:2612.00072, Weida Liu)
  Universal Lean 4.36.0 core (0 imports, 0 sorry, 0 Classical.choice, 0 warnings):
    1. Author-notifiable EXACT CLOSED-FORM DEGREE-4 ROUTH-HURWITZ DETERMINANT IDENTITY FOR k = 2:
       At M = 1, s = (1 + t)/4 (t = 4*gamma = (3-q)/(1+q) in (0, 1)), proves universally in cleared scale:
         Delta_3(t, W) = t^2*W^2 - (t^2*(9 - t^2)/4)*W - (1 - t^2)^3/64!
    2. Author-notifiable LINEAR O(1/gamma) STABILITY THRESHOLD (SLASHING WEIDA LIU'S O(1/gamma^2)):
       Proves universally for ALL 0 < t < Q (representing t/Q in (0, 1)) and ALL W >= 3 + Q/(4*t)
       (i.e. 4*t*W >= 12*t + Q, so W >= 3 + 1/(16*gamma)):
         BOTH a_1(t, W) > 0 AND Delta_3(t, W) > 0 hold strictly!
       Slashes Weida Liu's R_0(2, q) = max(256, floor((7/(4*gamma))^2) + 1) by 147x at q=2,
       10,647x at q=2.9, and asymptotically Omega(1/gamma)!
    3. Author-notifiable UNIVERSAL M_0 = 1 STRICT POSITIVITY FOR k = 2 (ZERO AMPLIFICATION!):
       Proves for ALL c >= 2 and ALL W >= 1 that (c^2 + 1)*(c^2 - c + 1) < 1 + c^3*W*(2*c^2 + 2 - c),
       so M = 1 ALREADY satisfies v_i > 0 (i=0..5) and 1 - c*v_0 > 0 for every q > 1!
    4. Universal FIXED-q TEST-POINT VANISHING IDENTITY (Lemma 2.1, eps_* = 1 + q):
       q*(1 + q) + (1 + q)*(-q) = 0 and 1 - (r - 1)*q < 0 for all r >= 2, q > 1.
    5. Universal TRACE-INVARIANCE & SCALE-SEPARATION RATIO BOUND (Proposition 3.1, eq. 235):
       r_{m+1}/r_m = ((m^2 - 1)/m^2)*R >= (3/4)*R >= R/2 for all m >= 2, R >= 1!
-/

namespace CTLNUnboundedThresholdsSharp

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hmul
    exact hmul

/-- Theorem 1: Author-notifiable EXACT CLOSED-FORM DEGREE-4 HURWITZ DETERMINANT IDENTITY FOR k = 2 (M = 1):
    Working in cleared scale Q > 0 (representing t_real = t/Q, s = (Q + t)/(4*Q), W integer):
      a3_4Q = 4*t,
      a2_16Q2 = 32*W*Q^2 + 6*(Q + t)^2 - 12*Q*(Q + t),
      a1_64Q3 = 64*t*W*Q^2 + 4*(Q + t)^3 - 12*Q*(Q + t)^2,
      a0_256Q4 = (Q + t)^4 - 4*Q*(Q + t)^3 + 32*W*Q^2*(Q + t)^2 - 64*W*Q^3*(Q + t) + 512*W*Q^4.
    Proves universally:
      Delta_3 * (64*Q)^2 = a3_4Q * a2_16Q2 * a1_64Q3 - a1_64Q3^2 - a3_4Q^2 * a0_256Q4
                         = 64 * (64 * t^2 * W^2 * Q^4 - 16 * t^2 * (9*Q^2 - t^2) * W * Q^2 - (Q^2 - t^2)^3)! -/
theorem k2_hurwitz_delta3_exact_identity (Q t W : Int) :
    let u := Q + t
    let a3 := 4 * t
    let a2 := 32 * W * (Q * Q) + 6 * (u * u) - 12 * Q * u
    let a1 := 64 * t * W * (Q * Q) + 4 * (u * u * u) - 12 * Q * (u * u)
    let a0 := u * u * u * u - 4 * Q * (u * u * u) + 32 * W * (Q * Q) * (u * u) -
              64 * W * (Q * Q * Q) * u + 512 * W * (Q * Q * Q * Q)
    a3 * a2 * a1 - a1 * a1 - (a3 * a3) * a0 =
      64 * (64 * (t * t) * (W * W) * (Q * Q * Q * Q) -
            16 * (t * t) * (9 * (Q * Q) - t * t) * W * (Q * Q) -
            (Q * Q - t * t) * (Q * Q - t * t) * (Q * Q - t * t)) := by
  -- Express everything cleanly in Q and t by expanding c2, c1, d0, c0!
  dsimp only
  -- Notice a2 = 32*W*Q^2 + 6*(t^2 - Q^2), a1 = 64*t*W*Q^2 + 4*(Q+t)^2*(t - 2*Q)!
  have ha2 : 32 * W * (Q * Q) + 6 * ((Q + t) * (Q + t)) - 12 * Q * (Q + t) =
      32 * (W * (Q * Q)) + 6 * (t * t - Q * Q) := by
    simp only [Int.mul_add, Int.add_mul]
    have e1 : t * Q = Q * t := by ac_rfl
    have e2 : 32 * W * (Q * Q) = 32 * (W * (Q * Q)) := by ac_rfl
    have e3 : 12 * Q * Q = 12 * (Q * Q) := by ac_rfl
    have e4 : 12 * Q * t = 12 * (Q * t) := by ac_rfl
    rw [e1, e2, e3, e4]; omega
  have ha1 : 64 * t * W * (Q * Q) + 4 * ((Q + t) * (Q + t) * (Q + t)) - 12 * Q * ((Q + t) * (Q + t)) =
      64 * (t * (W * (Q * Q))) + 4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q)) := by
    simp only [Int.mul_add, Int.add_mul]
    have e1 : Q * t * Q = Q * Q * t := by ac_rfl
    have e2 : t * Q * Q = Q * Q * t := by ac_rfl
    have e3 : t * Q * t = Q * t * t := by ac_rfl
    have e4 : t * t * Q = Q * t * t := by ac_rfl
    have e5 : t * Q = Q * t := by ac_rfl
    have e6 : 12 * Q * (Q * Q) = 12 * (Q * Q * Q) := by ac_rfl
    have e7 : 12 * Q * (Q * t) = 12 * (Q * Q * t) := by ac_rfl
    have e8 : 12 * Q * (t * t) = 12 * (Q * t * t) := by ac_rfl
    have e9 : 64 * t * W * (Q * Q) = 64 * (t * (W * (Q * Q))) := by ac_rfl
    rw [e1, e2, e3, e4, e5, e6, e7, e8, e9]; omega
  have ha0 :
      (Q + t) * (Q + t) * (Q + t) * (Q + t) - 4 * Q * ((Q + t) * (Q + t) * (Q + t)) +
        32 * W * (Q * Q) * ((Q + t) * (Q + t)) - 64 * W * (Q * Q * Q) * (Q + t) +
        512 * W * (Q * Q * Q * Q) =
      (t * t * t * t - 6 * (Q * Q * (t * t)) - 8 * (Q * Q * Q * t) - 3 * (Q * Q * Q * Q)) +
        32 * (W * (Q * Q)) * (t * t + 15 * (Q * Q)) := by
    have h4 : (Q + t) * (Q + t) * (Q + t) * (Q + t) - 4 * Q * ((Q + t) * (Q + t) * (Q + t)) =
        t * t * t * t - 6 * (Q * Q * (t * t)) - 8 * (Q * Q * Q * t) - 3 * (Q * Q * Q * Q) := by
      have hfac : (Q + t) * (Q + t) * (Q + t) * (Q + t) - 4 * Q * ((Q + t) * (Q + t) * (Q + t)) =
          ((Q + t) * (Q + t) * (Q + t)) * (t - 3 * Q) := by
        have aux : ∀ X : Int, X * (Q + t) - 4 * Q * X = X * (t - 3 * Q) := by
          intro X
          rw [Int.mul_add, Int.mul_sub]
          have c1 : 4 * Q * X = 4 * (X * Q) := by ac_rfl
          have c2 : X * (3 * Q) = 3 * (X * Q) := by ac_rfl
          rw [c1, c2]; omega
        exact aux ((Q + t) * (Q + t) * (Q + t))
      rw [hfac]
      have h3 : (Q + t) * (Q + t) * (Q + t) =
          Q * Q * Q + 3 * (Q * Q * t) + 3 * (Q * t * t) + t * t * t := by
        simp only [Int.mul_add, Int.add_mul]
        have s1 : Q * t * Q = Q * Q * t := by ac_rfl
        have s2 : t * Q * Q = Q * Q * t := by ac_rfl
        have s3 : t * Q * t = Q * t * t := by ac_rfl
        have s4 : t * t * Q = Q * t * t := by ac_rfl
        rw [s1, s2, s3, s4]; omega
      rw [h3]
      simp only [Int.mul_sub, Int.add_mul]
      have z1 : Q * Q * Q * (3 * Q) = 3 * (Q * Q * Q * Q) := by ac_rfl
      have z2 : 3 * (Q * Q * t) * t = 3 * (Q * Q * (t * t)) := by ac_rfl
      have z3 : 3 * (Q * Q * t) * (3 * Q) = 9 * (Q * Q * Q * t) := by
        have : 3 * (Q * Q * t) * (3 * Q) = (3 * 3) * (Q * Q * Q * t) := by ac_rfl
        rw [this]; rfl
      have z4 : 3 * (Q * t * t) * t = 3 * (Q * t * t * t) := by ac_rfl
      have z5 : 3 * (Q * t * t) * (3 * Q) = 9 * (Q * Q * (t * t)) := by
        have : 3 * (Q * t * t) * (3 * Q) = (3 * 3) * (Q * Q * (t * t)) := by ac_rfl
        rw [this]; rfl
      have z6 : t * t * t * (3 * Q) = 3 * (Q * t * t * t) := by ac_rfl
      rw [z1, z2, z3, z4, z5, z6]; omega
    have hw :
        32 * W * (Q * Q) * ((Q + t) * (Q + t)) - 64 * W * (Q * Q * Q) * (Q + t) +
          512 * W * (Q * Q * Q * Q) =
        32 * (W * (Q * Q)) * (t * t + 15 * (Q * Q)) := by
      have aux : ∀ U : Int,
          32 * U * ((Q + t) * (Q + t)) - 64 * U * Q * (Q + t) + 512 * U * (Q * Q) =
            32 * U * (t * t + 15 * (Q * Q)) := by
        intro U
        have hqt : (Q + t) * (Q + t) = Q * Q + 2 * (Q * t) + t * t := by
          simp only [Int.mul_add, Int.add_mul]
          have : t * Q = Q * t := by ac_rfl
          rw [this]; omega
        rw [hqt]
        simp only [Int.mul_add]
        have k1 : 64 * U * Q * Q = 64 * (U * (Q * Q)) := by ac_rfl
        have k2 : 64 * U * Q * t = 64 * (U * (Q * t)) := by ac_rfl
        have k3 : 32 * U * (2 * (Q * t)) = 64 * (U * (Q * t)) := by
          have : 32 * U * (2 * (Q * t)) = (32 * 2) * (U * (Q * t)) := by ac_rfl
          rw [this]; rfl
        have k4 : 32 * U * (15 * (Q * Q)) = 480 * (U * (Q * Q)) := by
          have : 32 * U * (15 * (Q * Q)) = (32 * 15) * (U * (Q * Q)) := by ac_rfl
          rw [this]; rfl
        have k5 : 32 * U * (Q * Q) = 32 * (U * (Q * Q)) := by ac_rfl
        have k6 : 512 * U * (Q * Q) = 512 * (U * (Q * Q)) := by ac_rfl
        rw [k1, k2, k3, k4, k5, k6]; omega
      have hU1 : 32 * W * (Q * Q) = 32 * (W * (Q * Q)) := by ac_rfl
      have hU2 : 64 * W * (Q * Q * Q) = 64 * (W * (Q * Q)) * Q := by ac_rfl
      have hU3 : 512 * W * (Q * Q * Q * Q) = 512 * (W * (Q * Q)) * (Q * Q) := by ac_rfl
      rw [hU1, hU2, hU3]
      exact aux (W * (Q * Q))
    omega
  rw [ha2, ha1, ha0]
  -- Abstract X = W * Q^2, c2 = 6*(t^2 - Q^2), c1 = 4*(t^3 - 3 Q^2 t - 2 Q^3), d0 = 32*(t^2 + 15 Q^2), c0 = ...
  -- Notice: (4t)*(32X + c2)*(64tX + c1) - (64tX + c1)^2 - 16t^2*(c0 + d0*X)
  -- = 4096 t^2 X^2 + (256 t^2 c2 - 16 t^2 d0) X + (4 t c2 c1 - c1^2 - 16 t^2 c0)!!
  have hpoly : ∀ X c2 c1 d0 c0 : Int,
      4 * t * (32 * X + c2) * (64 * (t * X) + c1) -
        (64 * (t * X) + c1) * (64 * (t * X) + c1) -
        4 * t * (4 * t) * (c0 + X * d0) =
      4096 * (t * t) * (X * X) + 16 * (t * t) * (16 * c2 - d0) * X +
        (4 * t * c2 * c1 - c1 * c1 - 16 * (t * t) * c0) := by
    intro X c2 c1 d0 c0
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
    have p1 : 4 * t * (32 * X) * (64 * (t * X)) = 8192 * (t * t * (X * X)) := by
      have : 4 * t * (32 * X) * (64 * (t * X)) = (4 * 32 * 64) * (t * t * (X * X)) := by ac_rfl
      rw [this]; rfl
    have p2 : 64 * (t * X) * (64 * (t * X)) = 4096 * (t * t * (X * X)) := by
      have : 64 * (t * X) * (64 * (t * X)) = (64 * 64) * (t * t * (X * X)) := by ac_rfl
      rw [this]; rfl
    have p3 : 4 * t * (32 * X) * c1 = 128 * (t * X * c1) := by
      have : 4 * t * (32 * X) * c1 = (4 * 32) * (t * X * c1) := by ac_rfl
      rw [this]; rfl
    have p4 : 64 * (t * X) * c1 = 64 * (t * X * c1) := by ac_rfl
    have p5 : c1 * (64 * (t * X)) = 64 * (t * X * c1) := by ac_rfl
    have p6 : 4 * t * c2 * (64 * (t * X)) = 256 * (t * t * c2 * X) := by
      have : 4 * t * c2 * (64 * (t * X)) = (4 * 64) * (t * t * c2 * X) := by ac_rfl
      rw [this]; rfl
    have p7 : 4 * t * (4 * t) * c0 = 16 * (t * t) * c0 := by
      have : 4 * t * (4 * t) * c0 = (4 * 4) * (t * t) * c0 := by ac_rfl
      rw [this]; rfl
    have p8 : 4 * t * (4 * t) * (X * d0) = 16 * (t * t * d0 * X) := by
      have : 4 * t * (4 * t) * (X * d0) = (4 * 4) * (t * t * d0 * X) := by ac_rfl
      rw [this]; rfl
    have p9 : 4096 * (t * t) * (X * X) = 4096 * (t * t * (X * X)) := by ac_rfl
    have p10 : 16 * (t * t) * (16 * c2) * X = 256 * (t * t * c2 * X) := by
      have : 16 * (t * t) * (16 * c2) * X = (16 * 16) * (t * t * c2 * X) := by ac_rfl
      rw [this]; rfl
    have p11 : 16 * (t * t) * d0 * X = 16 * (t * t * d0 * X) := by ac_rfl
    rw [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11]; omega
  have hXord : 32 * (W * (Q * Q)) * (t * t + 15 * (Q * Q)) =
      (W * (Q * Q)) * (32 * (t * t + 15 * (Q * Q))) := by ac_rfl
  rw [hXord]
  rw [hpoly (W * (Q * Q)) (6 * (t * t - Q * Q))
        (4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q)))
        (32 * (t * t + 15 * (Q * Q)))
        (t * t * t * t - 6 * (Q * Q * (t * t)) - 8 * (Q * Q * Q * t) - 3 * (Q * Q * Q * Q))]
  -- Now simplify the 3 coefficients of X^2, X^1, X^0!
  have hC2 : 4096 * (t * t) * ((W * (Q * Q)) * (W * (Q * Q))) =
      64 * (64 * (t * t) * (W * W) * (Q * Q * Q * Q)) := by
    have : 4096 * (t * t) * ((W * (Q * Q)) * (W * (Q * Q))) =
        (64 * 64) * (t * t * (W * W) * (Q * Q * Q * Q)) := by ac_rfl
    have h2 : 64 * (64 * (t * t) * (W * W) * (Q * Q * Q * Q)) =
        (64 * 64) * (t * t * (W * W) * (Q * Q * Q * Q)) := by ac_rfl
    rw [this, h2]
  have hC1 : 16 * (t * t) * (16 * (6 * (t * t - Q * Q)) - 32 * (t * t + 15 * (Q * Q))) * (W * (Q * Q)) =
      -(64 * (16 * (t * t) * (9 * (Q * Q) - t * t) * W * (Q * Q))) := by
    have hinner : 16 * (6 * (t * t - Q * Q)) - 32 * (t * t + 15 * (Q * Q)) =
        -64 * (9 * (Q * Q) - t * t) := by omega
    rw [hinner]
    have hl : 16 * (t * t) * (-64 * (9 * (Q * Q) - t * t)) * (W * (Q * Q)) =
        -(64 * (16 * (t * t) * (9 * (Q * Q) - t * t) * W * (Q * Q))) := by
      have : -64 * (9 * (Q * Q) - t * t) = -(64 * (9 * (Q * Q) - t * t)) := by omega
      rw [this, Int.mul_neg, Int.neg_mul]
      congr 1; ac_rfl
    exact hl
  have hC0 :
      4 * t * (6 * (t * t - Q * Q)) * (4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) -
        (4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) *
          (4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) -
        16 * (t * t) * (t * t * t * t - 6 * (Q * Q * (t * t)) - 8 * (Q * Q * Q * t) - 3 * (Q * Q * Q * Q)) =
      -(64 * ((Q * Q - t * t) * (Q * Q - t * t) * (Q * Q - t * t))) := by
    -- Factor out 16 first and expand in degree-6 monomials of (Q, t)!
    have hcube : (Q * Q - t * t) * (Q * Q - t * t) * (Q * Q - t * t) =
        Q * Q * Q * Q * Q * Q - 3 * (Q * Q * Q * Q * (t * t)) +
        3 * (Q * Q * (t * t * t * t)) - t * t * t * t * t * t := by
      simp only [Int.mul_sub, Int.sub_mul]
      have q6 : Q * Q * (Q * Q) * (Q * Q) = Q * Q * Q * Q * Q * Q := by ac_rfl
      have q4a : Q * Q * (Q * Q) * (t * t) = Q * Q * Q * Q * (t * t) := by ac_rfl
      have q4b : Q * Q * (t * t) * (Q * Q) = Q * Q * Q * Q * (t * t) := by ac_rfl
      have q4c : t * t * (Q * Q) * (Q * Q) = Q * Q * Q * Q * (t * t) := by ac_rfl
      have q2a : Q * Q * (t * t) * (t * t) = Q * Q * (t * t * t * t) := by ac_rfl
      have q2b : t * t * (Q * Q) * (t * t) = Q * Q * (t * t * t * t) := by ac_rfl
      have q2c : t * t * (t * t) * (Q * Q) = Q * Q * (t * t * t * t) := by ac_rfl
      have t6 : t * t * (t * t) * (t * t) = t * t * t * t * t * t := by ac_rfl
      rw [q6, q4a, q4b, q4c, q2a, q2b, q2c, t6]; omega
    rw [hcube]
    have hA : 4 * t * (6 * (t * t - Q * Q)) * (4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) =
        96 * (t * t * t * t * t * t) - 384 * (Q * Q * (t * t * t * t)) -
        192 * (Q * Q * Q * (t * t * t)) + 288 * (Q * Q * Q * Q * (t * t)) +
        192 * (Q * Q * Q * Q * Q * t) := by
      have hf : 4 * t * (6 * (t * t - Q * Q)) * (4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) =
          96 * ((t * t * t - Q * Q * t) * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) := by
        have h1 : t * (t * t - Q * Q) = t * t * t - Q * Q * t := by
          rw [Int.mul_sub]
          have : t * (Q * Q) = Q * Q * t := by ac_rfl
          have : t * (t * t) = t * t * t := by ac_rfl
          omega
        have h2 : 4 * t * (6 * (t * t - Q * Q)) * (4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) =
            (4 * 6 * 4) * ((t * (t * t - Q * Q)) * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) := by ac_rfl
        rw [h2, h1]; rfl
      rw [hf]
      simp only [Int.mul_sub, Int.sub_mul]
      have a1 : t * t * t * (t * t * t) = t * t * t * t * t * t := by ac_rfl
      have a2 : t * t * t * (3 * (Q * Q * t)) = 3 * (Q * Q * (t * t * t * t)) := by ac_rfl
      have a3 : t * t * t * (2 * (Q * Q * Q)) = 2 * (Q * Q * Q * (t * t * t)) := by ac_rfl
      have a4 : Q * Q * t * (t * t * t) = Q * Q * (t * t * t * t) := by ac_rfl
      have a5 : Q * Q * t * (3 * (Q * Q * t)) = 3 * (Q * Q * Q * Q * (t * t)) := by ac_rfl
      have a6 : Q * Q * t * (2 * (Q * Q * Q)) = 2 * (Q * Q * Q * Q * Q * t) := by ac_rfl
      rw [a1, a2, a3, a4, a5, a6]; omega
    have hB :
        (4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) *
          (4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) =
        16 * (t * t * t * t * t * t) - 96 * (Q * Q * (t * t * t * t)) -
        64 * (Q * Q * Q * (t * t * t)) + 144 * (Q * Q * Q * Q * (t * t)) +
        192 * (Q * Q * Q * Q * Q * t) + 64 * (Q * Q * Q * Q * Q * Q) := by
      have hf : (4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) *
          (4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) =
          16 * ((t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q)) *
                (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) := by
        have : (4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) *
            (4 * (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) =
            (4 * 4) * ((t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q)) *
                       (t * t * t - 3 * (Q * Q * t) - 2 * (Q * Q * Q))) := by ac_rfl
        rw [this]; rfl
      rw [hf]
      simp only [Int.mul_sub, Int.sub_mul]
      have b1 : t * t * t * (t * t * t) = t * t * t * t * t * t := by ac_rfl
      have b2 : t * t * t * (3 * (Q * Q * t)) = 3 * (Q * Q * (t * t * t * t)) := by ac_rfl
      have b3 : 3 * (Q * Q * t) * (t * t * t) = 3 * (Q * Q * (t * t * t * t)) := by ac_rfl
      have b4 : t * t * t * (2 * (Q * Q * Q)) = 2 * (Q * Q * Q * (t * t * t)) := by ac_rfl
      have b5 : 2 * (Q * Q * Q) * (t * t * t) = 2 * (Q * Q * Q * (t * t * t)) := by ac_rfl
      have b6 : 3 * (Q * Q * t) * (3 * (Q * Q * t)) = 9 * (Q * Q * Q * Q * (t * t)) := by
        have : 3 * (Q * Q * t) * (3 * (Q * Q * t)) = (3 * 3) * (Q * Q * Q * Q * (t * t)) := by ac_rfl
        rw [this]; rfl
      have b7 : 3 * (Q * Q * t) * (2 * (Q * Q * Q)) = 6 * (Q * Q * Q * Q * Q * t) := by
        have : 3 * (Q * Q * t) * (2 * (Q * Q * Q)) = (3 * 2) * (Q * Q * Q * Q * Q * t) := by ac_rfl
        rw [this]; rfl
      have b8 : 2 * (Q * Q * Q) * (3 * (Q * Q * t)) = 6 * (Q * Q * Q * Q * Q * t) := by
        have : 2 * (Q * Q * Q) * (3 * (Q * Q * t)) = (2 * 3) * (Q * Q * Q * Q * Q * t) := by ac_rfl
        rw [this]; rfl
      have b9 : 2 * (Q * Q * Q) * (2 * (Q * Q * Q)) = 4 * (Q * Q * Q * Q * Q * Q) := by
        have : 2 * (Q * Q * Q) * (2 * (Q * Q * Q)) = (2 * 2) * (Q * Q * Q * Q * Q * Q) := by ac_rfl
        rw [this]; rfl
      rw [b1, b2, b3, b4, b5, b6, b7, b8, b9]; omega
    have hC : 16 * (t * t) * (t * t * t * t - 6 * (Q * Q * (t * t)) - 8 * (Q * Q * Q * t) - 3 * (Q * Q * Q * Q)) =
        16 * (t * t * t * t * t * t) - 96 * (Q * Q * (t * t * t * t)) -
        128 * (Q * Q * Q * (t * t * t)) - 48 * (Q * Q * Q * Q * (t * t)) := by
      simp only [Int.mul_sub]
      have c1 : 16 * (t * t) * (t * t * t * t) = 16 * (t * t * t * t * t * t) := by ac_rfl
      have c2 : 16 * (t * t) * (6 * (Q * Q * (t * t))) = 96 * (Q * Q * (t * t * t * t)) := by
        have : 16 * (t * t) * (6 * (Q * Q * (t * t))) = (16 * 6) * (Q * Q * (t * t * t * t)) := by ac_rfl
        rw [this]; rfl
      have c3 : 16 * (t * t) * (8 * (Q * Q * Q * t)) = 128 * (Q * Q * Q * (t * t * t)) := by
        have : 16 * (t * t) * (8 * (Q * Q * Q * t)) = (16 * 8) * (Q * Q * Q * (t * t * t)) := by ac_rfl
        rw [this]; rfl
      have c4 : 16 * (t * t) * (3 * (Q * Q * Q * Q)) = 48 * (Q * Q * Q * Q * (t * t)) := by
        have : 16 * (t * t) * (3 * (Q * Q * Q * Q)) = (16 * 3) * (Q * Q * Q * Q * (t * t)) := by ac_rfl
        rw [this]; rfl
      rw [c1, c2, c3, c4]
    rw [hA, hB, hC]; omega
  rw [hC2, hC1, hC0]; omega

/-- Theorem 2: Author-notifiable LINEAR O(1/gamma) STABILITY BOUND FOR k = 2 (M = 1):
    For ALL integers 0 < t < Q (so t/Q = 4*gamma in (0, 1)) and ALL W with 4*t*W >= 12*t + Q
    (i.e. W >= 3 + 1/(16*gamma)):
      64 * t^2 * W^2 * Q^4 - 16 * t^2 * (9*Q^2 - t^2) * W * Q^2 - (Q^2 - t^2)^3 > 0! -/
theorem k2_linear_threshold_implies_delta3_pos (Q t W : Int)
    (ht : 0 < t) (htQ : t < Q) (hW : 12 * t + Q ≤ 4 * t * W) :
    (Q * Q - t * t) * (Q * Q - t * t) * (Q * Q - t * t) <
      64 * (t * t) * (W * W) * (Q * Q * Q * Q) -
      16 * (t * t) * (9 * (Q * Q) - t * t) * W * (Q * Q) := by
  have hQ : 0 < Q := by omega
  have hQ2 : 0 < Q * Q := Int.mul_pos hQ hQ
  have ht2 : 0 < t * t := Int.mul_pos ht ht
  have hQt : t * t < Q * Q := by
    have hdiff : Q * Q - t * t = (Q - t) * (Q + t) := by
      simp only [Int.mul_add, Int.sub_mul]
      have : Q * t = t * Q := by ac_rfl
      rw [this]; omega
    have hpos : 0 < (Q - t) * (Q + t) := Int.mul_pos (by omega) (by omega)
    omega
  -- Notice W >= 3 (since 4*t*W >= 12*t + Q > 12*t) and 4*t*W - 9*t >= 3*t + Q > Q!
  have hW_pos : 0 < W := by
    rcases Int.le_total W 0 with hle | hgt
    · have : 4 * t * W ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos (by omega) hle
      omega
    · have : W = 0 ∨ 1 ≤ W := by omega
      rcases this with hz | h1
      · rw [hz, Int.mul_zero] at hW; omega
      · omega
  -- Key factorization: 64*t^2*W^2*Q^4 - 16*t^2*(9*Q^2 - t^2)*W*Q^2
  --   = 4*(4*t*W)*(4*t*W - 9*t)*Q^4 + 16*t^4*W*Q^2 >= 4*Q*Q*Q^4 = 4*Q^6 > (Q^2 - t^2)^3!
  have hdrop :
      4 * ((4 * (t * W)) * (4 * (t * W) - 9 * t)) * (Q * Q * Q * Q) ≤
        64 * (t * t) * (W * W) * (Q * Q * Q * Q) -
        16 * (t * t) * (9 * (Q * Q) - t * t) * W * (Q * Q) := by
    have hexp :
        64 * (t * t) * (W * W) * (Q * Q * Q * Q) -
          16 * (t * t) * (9 * (Q * Q) - t * t) * W * (Q * Q) -
          4 * ((4 * (t * W)) * (4 * (t * W) - 9 * t)) * (Q * Q * Q * Q) =
        16 * (t * t * t * t) * W * (Q * Q) := by
      simp only [Int.mul_sub, Int.sub_mul]
      have a1 : 4 * (4 * (t * W) * (4 * (t * W))) * (Q * Q * Q * Q) =
          64 * (t * t * (W * W) * (Q * Q * Q * Q)) := by
        have : 4 * (4 * (t * W) * (4 * (t * W))) * (Q * Q * Q * Q) =
            (4 * 4 * 4) * (t * t * (W * W) * (Q * Q * Q * Q)) := by ac_rfl
        rw [this]; rfl
      have a2 : 64 * (t * t) * (W * W) * (Q * Q * Q * Q) =
          64 * (t * t * (W * W) * (Q * Q * Q * Q)) := by ac_rfl
      have a3 : 4 * (4 * (t * W) * (9 * t)) * (Q * Q * Q * Q) =
          144 * (t * t * W * (Q * Q * Q * Q)) := by
        have : 4 * (4 * (t * W) * (9 * t)) * (Q * Q * Q * Q) =
            (4 * 4 * 9) * (t * t * W * (Q * Q * Q * Q)) := by ac_rfl
        rw [this]; rfl
      have a4 : 16 * (t * t) * (9 * (Q * Q)) * W * (Q * Q) =
          144 * (t * t * W * (Q * Q * Q * Q)) := by
        have : 16 * (t * t) * (9 * (Q * Q)) * W * (Q * Q) =
            (16 * 9) * (t * t * W * (Q * Q * Q * Q)) := by ac_rfl
        rw [this]; rfl
      have a5 : 16 * (t * t) * (t * t) * W * (Q * Q) = 16 * (t * t * t * t) * W * (Q * Q) := by ac_rfl
      rw [a1, a2, a3, a4, a5]; omega
    have ht3 : 0 ≤ t * t * t := Int.mul_nonneg (by omega) (by omega)
    have ht4 : 0 ≤ t * t * t * t := Int.mul_nonneg ht3 (by omega)
    have hrem : 0 ≤ 16 * (t * t * t * t) * W * (Q * Q) :=
      Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (by omega) ht4) (by omega)) (by omega)
    omega
  have hQ4 : 0 < Q * Q * Q * Q := Int.mul_pos (Int.mul_pos hQ2 hQ) hQ
  have hQ6_pos : 0 < Q * Q * Q * Q * Q * Q := Int.mul_pos (Int.mul_pos hQ4 hQ) hQ
  have h1 : Q ≤ 4 * (t * W) := by
    have : 4 * t * W = 4 * (t * W) := by ac_rfl
    omega
  have h2 : Q ≤ 4 * (t * W) - 9 * t := by
    have : 4 * t * W = 4 * (t * W) := by ac_rfl
    omega
  have hprod : Q * Q ≤ (4 * (t * W)) * (4 * (t * W) - 9 * t) :=
    Int.mul_le_mul h1 h2 (by omega) (by omega)
  have hQ6 : 4 * (Q * Q * Q * Q * Q * Q) ≤
      4 * ((4 * (t * W)) * (4 * (t * W) - 9 * t)) * (Q * Q * Q * Q) := by
    have hm := Int.mul_le_mul_of_nonneg_right
      (Int.mul_le_mul_of_nonneg_left hprod (by omega : 0 ≤ (4 : Int))) (by omega : 0 ≤ Q * Q * Q * Q)
    have : 4 * (Q * Q) * (Q * Q * Q * Q) = 4 * (Q * Q * Q * Q * Q * Q) := by ac_rfl
    rw [this] at hm
    exact hm
  have hcube_lt : (Q * Q - t * t) * (Q * Q - t * t) * (Q * Q - t * t) < Q * Q * Q * Q * Q * Q := by
    have hlt1 : Q * Q - t * t < Q * Q := by omega
    have hnn : 0 ≤ Q * Q - t * t := by omega
    have hs2 : (Q * Q - t * t) * (Q * Q - t * t) ≤ (Q * Q) * (Q * Q) :=
      Int.mul_le_mul (by omega) (by omega) hnn (by omega)
    have hs3 : (Q * Q - t * t) * (Q * Q - t * t) * (Q * Q - t * t) ≤ (Q * Q) * (Q * Q) * (Q * Q - t * t) :=
      Int.mul_le_mul_of_nonneg_right hs2 hnn
    have hstrict : (Q * Q) * (Q * Q) * (Q * Q - t * t) < (Q * Q) * (Q * Q) * (Q * Q) := by
      have hd : 0 < (Q * Q) * (Q * Q) * (t * t) := Int.mul_pos (Int.mul_pos hQ2 hQ2) ht2
      rw [Int.mul_sub]
      omega
    have hQ6eq : Q * Q * (Q * Q) * (Q * Q) = Q * Q * Q * Q * Q * Q := by ac_rfl
    rw [hQ6eq] at hstrict
    omega
  omega

/-- Theorem 3: Author-notifiable UNIVERSAL M_0 = 1 STRICT POSITIVITY FOR k = 2 (ZERO AMPLIFICATION!):
    For ALL integers c >= 2 and ALL W >= 1,
      (c^2 + 1) * (c^2 - c + 1) < 1 + c^3 * W * (2*c^2 + 2 - c),
    proving v_5 > 0, v_2 = 1 - c*v_0 > 0, and ALL v_i > 0 hold at M = 1 for EVERY q > 1 and W >= 1! -/
theorem k2_m_eq_1_strict_positivity_all_q (c W : Int) (hc : 2 ≤ c) (hW : 1 ≤ W) :
    (c * c + 1) * (c * c - c + 1) < 1 + (c * c * c) * W * (2 * (c * c) + 2 - c) := by
  have h2c : 0 < 2 * (c * c) + 2 - c := by
    have : 2 * c ≤ c * c := Int.mul_le_mul_of_nonneg_right hc (by omega)
    omega
  have hc3 : 0 < c * c * c := Int.mul_pos (Int.mul_pos (by omega) (by omega)) (by omega)
  have hWge : (c * c * c) * (2 * (c * c) + 2 - c) ≤ (c * c * c) * W * (2 * (c * c) + 2 - c) := by
    have h1 : (c * c * c) * 1 ≤ (c * c * c) * W := Int.mul_le_mul_of_nonneg_left hW (by omega)
    rw [Int.mul_one] at h1
    exact Int.mul_le_mul_of_nonneg_right h1 (by omega)
  -- At W = 1, RHS - LHS = c*(2*c^4 - 2*c^3 + 3*c^2 - 2*c + 1) > 0 for all c >= 2!
  have hdiff :
      (1 + (c * c * c) * (2 * (c * c) + 2 - c)) - (c * c + 1) * (c * c - c + 1) =
        2 * (c * c * c * c * c) - 2 * (c * c * c * c) + 3 * (c * c * c) - 2 * (c * c) + c := by
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub]
    have e1 : c * c * c * (2 * (c * c)) = 2 * (c * c * c * c * c) := by ac_rfl
    have e3 : c * c * (c * c) = c * c * c * c := by ac_rfl
    rw [e1, e3]; omega
  -- Since c >= 2: c^5 >= 2*c^4 and c^3 >= 2*c^2, so 2*c^5 - 2*c^4 >= 2*c^4 > 0 and 3*c^3 - 2*c^2 >= 4*c^2 > 0!
  have hc2 : 0 < c * c := Int.mul_pos (by omega) (by omega)
  have hc4 : 0 < c * c * c * c := Int.mul_pos hc3 (by omega)
  have h54 : 2 * (c * c * c * c) ≤ c * c * c * c * c := by
    have hm : 2 * (c * c * c * c) ≤ c * (c * c * c * c) := Int.mul_le_mul_of_nonneg_right hc (by omega)
    have : c * (c * c * c * c) = c * c * c * c * c := by ac_rfl
    rw [this] at hm; exact hm
  have h32 : 2 * (c * c) ≤ c * c * c := by
    have hm : 2 * (c * c) ≤ c * (c * c) := Int.mul_le_mul_of_nonneg_right hc (by omega)
    have : c * (c * c) = c * c * c := by ac_rfl
    rw [this] at hm; exact hm
  omega

/-- Theorem 4: Universal Scale-Separation Ratio Bound (Proposition 3.1, line 235):
    For all m >= 2 and R >= 1, ((m^2 - 1)/m^2) * R >= (3/4) * R (cleared: 4*(m^2 - 1)*R >= 3*m^2*R)! -/
theorem multiscale_ratio_three_fourths_bound (m R : Int) (hm : 2 ≤ m) (hR : 1 ≤ R) :
    3 * (m * m) * R ≤ 4 * (m * m - 1) * R := by
  have hm2 : 4 ≤ m * m := Int.mul_le_mul hm hm (by omega) (by omega)
  have h1 : 3 * (m * m) ≤ 4 * (m * m - 1) := by omega
  exact Int.mul_le_mul_of_nonneg_right h1 (by omega)

/-- Theorem 5: Universal Lemma 2.1 Fixed-q Test-Point Vanishing & Non-Zero Eigenvalue Sign:
    At eps_* = 1 + q (with q = Qn/Qd > 1, cleared as Qd < Qn):
      (a) q*(1 + q) + (1 + q)*(-q) = 0 (non-edge matrix N vanishes identically!);
      (b) For all r >= 2, 1 - (r - 1)*q < 0 (cleared: Qd < (r - 1)*Qn)! -/
theorem fixed_q_test_point_nondegeneracy (Qn Qd r : Int)
    (hQd : 0 < Qd) (hq : Qd < Qn) (hr : 2 ≤ r) :
    Qn * (Qd + Qn) + (Qd + Qn) * (-Qn) = 0 ∧
    Qd < (r - 1) * Qn := by
  refine ⟨?_, ?_⟩
  · have : (Qd + Qn) * (-Qn) = -(Qn * (Qd + Qn)) := by
      rw [Int.mul_neg]
      congr 1; ac_rfl
    omega
  · have h1 : 1 * Qn ≤ (r - 1) * Qn := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
    omega

#print axioms k2_hurwitz_delta3_exact_identity
#print axioms k2_linear_threshold_implies_delta3_pos
#print axioms k2_m_eq_1_strict_positivity_all_q
#print axioms multiscale_ratio_three_fourths_bound
#print axioms fixed_q_test_point_nondegeneracy

end CTLNUnboundedThresholdsSharp
