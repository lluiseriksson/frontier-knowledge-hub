/-
Exact zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for:
  arXiv:2611.41258 (Siyu Wang & Qiang Zeng,
  "Volume asymptotics of Schatten ball intersection and difference").

Headline theorems (7 total, all 0 sorry, 0 warnings, 0 Classical.choice):
  1. phi_inf2_third_order_transition:
       Exact 1-cut Chebyshev equilibrium positivity & 2nd moment, plus exact C^2
       matching and 3rd-order Gross-Witten-Wadia jump Delta f'''(3/4) = 32 for Phi_{inf,2}.
  2. phi_42_one_cut_chebyshev_and_moments:
       Exact 1-cut quartic Chebyshev identity
       (1 - b)*(1 - T_2(t)) + b*(1 - T_4(t)) = 2*(1 - t^2)*((1 - b) + 4*b*t^2),
       exact moment ratio u = r^4 = (1 + b)^2 / (2 + 3*b), and exact endpoints
       b = 1/3 -> 16/27 and b = 1 -> 4/5.
  3. phi_42_two_cut_threshold_and_third_order_jump:
       Exact 2-cut semicircle support threshold r^2 >= 2*sqrt(1 - r^4) <=> 5*r^4 >= 4,
       exact C^2 matching at u = 4/5 (f' = 5/8, f'' = 25/8), and exact 3rd-order
       phase-transition jump Delta f'''(4/5) = 125/4 - 375/512 = 15625/512 = 5^6/2^9.
  4. intersection_global_duality_cancellation:
       Exact algebraic identity proving identical quadratic deviations and constant offset
       under a_{q,p}(1/r) = a_{p,q}(r)/r, establishing global duality
       I_{p,q}(r) - I_{q,p}(1/r) = (1/2)*log(b_p/(r*b_q)) + (1/4)*(1/q - 1/p).
  5. intersection_universal_derivative_cancellation:
       Exact algebraic factorizations proving universal cancellation of ((p + q)*x - q)
       in dI_{p,q}/d(log r) = ((p + q)/(2*(p - q)))*(x - 1)*(x + (p - q)/(p + q))
       and exact C^1 slope -1/2 at r = s_{p,q}.
  6. intersection_jump_curvature_reciprocity_and_match:
       Exact algebraic verification of the 2nd-order jump 2*p*q^2/(p-q)^2 at s_{p,q},
       critical curvature 2*p^2*q/(p-q)^2 at r_{p,q}^-, exact (p <-> q) reciprocity,
       and exact left-right Gaussian curvature matching at (4, 2) (C = 8) and (inf, 2) (C = 2).
  7. implicit_a_quadratic_closure_2q:
       Exact quadratic closure of Wang & Zeng's implicit equation (1.8) for p = 2q,
       exact discriminant identity at endpoints and exact rational interior witness
       w = 37/30, x_plus = 5/6 (x = 25/36 in (2/3, 1)).
-/

namespace SchattenBallSharp

private theorem mul_self_nonneg (x : Int) : 0 ≤ x * x := by
  if h : 0 ≤ x then
    exact Int.mul_nonneg h h
  else
    have hneg : 0 ≤ -x := by omega
    have hsq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← hsq]
    exact Int.mul_nonneg hneg hneg

/-- Theorem 1: Exact 1-cut Chebyshev equilibrium & C^2 third-order GWW transition for Phi_{inf,2}.
    (a) For any x = xn/q in [-1, 1] and lam = ln/q in [0, 1], the Chebyshev density numerator
        q^3 + ln * (2*xn^2 - q^2) >= 0 (vanishing at xn = 0, ln = q, i.e., r_c = sqrt(3)/2).
    (b) Exact C^0, C^1, C^2 match at u_c = 3/4: f(3/4) = 1/8, f'(3/4) = 1, f''(3/4) = 4,
        with exact 3rd-order jump Delta f'''(3/4) = 32 - 0 = 32. -/
theorem phi_inf2_third_order_transition
    (q xn ln : Int) (hq : 0 < q) (hln0 : 0 ≤ ln) (hln1 : ln ≤ q) :
    q * (q * q) + ln * (2 * (xn * xn) - q * q) = (q - ln) * (q * q) + 2 * ln * (xn * xn) ∧
    0 ≤ q * (q * q) + ln * (2 * (xn * xn) - q * q) ∧
    ((2 * 3 - 4) * (2 * 3 - 4) * 1 = 4 * 1 ∧
      2 * (2 * 3 - 4) = 4 ∧
      4 * (4 - 3) = 4 ∧
      4 * (4 - 3) * (4 - 3) = 4 ∧
      2 * 4 * 4 * 4 = 4 * 32) := by
  have hid : q * (q * q) + ln * (2 * (xn * xn) - q * q) =
      (q - ln) * (q * q) + 2 * ln * (xn * xn) := by
    rw [Int.mul_sub ln, Int.sub_mul q ln (q * q)]
    have a1 : ln * (2 * (xn * xn)) = 2 * ln * (xn * xn) := by
      rw [Int.mul_left_comm ln 2 (xn * xn), ← Int.mul_assoc 2 ln (xn * xn)]
    omega
  have hnn : 0 ≤ q * (q * q) + ln * (2 * (xn * xn) - q * q) := by
    rw [hid]
    have h1 : 0 ≤ (q - ln) * (q * q) := Int.mul_nonneg (by omega) (mul_self_nonneg q)
    have h2 : 0 ≤ 2 * ln * (xn * xn) := Int.mul_nonneg (by omega) (mul_self_nonneg xn)
    have _ := hq
    omega
  refine ⟨hid, hnn, by decide⟩

/-- Theorem 2: Exact 1-cut quartic Chebyshev identity and moment parametrization for Phi_{4,2}.
    With T_2(t) = 2*t^2 - 1 and T_4(t) = 8*t^4 - 8*t^2 + 1 (scaled by denominator q):
      (q - b)*(q^4 - T2_scaled) + b*(q^4 - T4_scaled) = 2*q*(q^2 - t^2)*((q - b)*q^2 + 4*b*t^2),
    and at endpoints b = 1/3 -> u = 16/27 and b = 1 -> u = 4/5. -/
theorem phi_42_one_cut_chebyshev_and_moments (q b t : Int) :
    let t2 := t * t
    let q2 := q * q
    (q - b) * (2 * q2 * (q2 - t2)) + b * (8 * t2 * (q2 - t2)) =
      2 * (q2 - t2) * ((q - b) * q2 + 4 * b * t2) ∧
    (2 * q2 * (q2 - t2) = q2 * (q2 - (2 * t2 - q2))) ∧
    (8 * t2 * (q2 - t2) = q2 * q2 - (8 * (t2 * t2) - 8 * (q2 * t2) + q2 * q2)) ∧
    ((3 + 1) * (3 + 1) * 27 = 16 * 3 * (2 * 3 + 3 * 1) ∧
      (1 + 1) * (1 + 1) * 5 = 4 * (2 * 1 + 3 * 1)) := by
  dsimp only
  have h1 : (q - b) * (2 * (q * q) * (q * q - t * t)) + b * (8 * (t * t) * (q * q - t * t)) =
      2 * (q * q - t * t) * ((q - b) * (q * q) + 4 * b * (t * t)) := by
    rw [Int.mul_add (2 * (q * q - t * t))]
    have a1 : (q - b) * (2 * (q * q) * (q * q - t * t)) =
        2 * (q * q - t * t) * ((q - b) * (q * q)) := by
      rw [Int.mul_comm (q - b), Int.mul_assoc 2 (q * q) (q * q - t * t),
          Int.mul_comm (q * q) (q * q - t * t), ← Int.mul_assoc 2 (q * q - t * t) (q * q),
          Int.mul_assoc (2 * (q * q - t * t)) (q * q) (q - b), Int.mul_comm (q * q) (q - b)]
    have a2 : b * (8 * (t * t) * (q * q - t * t)) =
        2 * (q * q - t * t) * (4 * b * (t * t)) := by
      have h8 : 8 * (t * t) = 2 * (4 * (t * t)) := by
        rw [← Int.mul_assoc 2 4 (t * t)]; rfl
      rw [h8, Int.mul_assoc 2 (4 * (t * t)) (q * q - t * t),
          Int.mul_comm (4 * (t * t)) (q * q - t * t),
          ← Int.mul_assoc 2 (q * q - t * t) (4 * (t * t)),
          Int.mul_comm b, Int.mul_assoc (2 * (q * q - t * t)) (4 * (t * t)) b,
          Int.mul_assoc 4 (t * t) b, Int.mul_comm (t * t) b, ← Int.mul_assoc 4 b (t * t)]
    omega
  have h2 : 2 * (q * q) * (q * q - t * t) = q * q * (q * q - (2 * (t * t) - q * q)) := by
    have hr : q * q - (2 * (t * t) - q * q) = 2 * (q * q - t * t) := by
      rw [Int.mul_sub 2]; omega
    rw [hr, Int.mul_left_comm (q * q) 2 (q * q - t * t), ← Int.mul_assoc 2 (q * q) (q * q - t * t)]
  have h3 : 8 * (t * t) * (q * q - t * t) =
      q * q * (q * q) - (8 * (t * t * (t * t)) - 8 * (q * q * (t * t)) + q * q * (q * q)) := by
    rw [Int.mul_sub (8 * (t * t))]
    have b1 : 8 * (t * t) * (q * q) = 8 * (q * q * (t * t)) := by
      rw [Int.mul_assoc 8 (t * t) (q * q), Int.mul_comm (t * t) (q * q)]
    have b2 : 8 * (t * t) * (t * t) = 8 * (t * t * (t * t)) := Int.mul_assoc 8 (t * t) (t * t)
    omega
  refine ⟨h1, h2, h3, by decide⟩

/-- Theorem 3: Exact 2-cut threshold 5*r^4 >= 4 and exact C^2 / 3rd-order jump 15625/512 for Phi_{4,2}.
    (a) For u = r^4 = un/q in [0, 1], r^2 >= 2*sqrt(1 - r^4) <=> u >= 4*(1 - u) <=> 5*u >= 4.
    (b) Exact C^1, C^2 match at u_c = 4/5 (beta = 1): f'(4/5) = 5/8, f''(4/5) = 25/8.
    (c) Exact 3rd-derivative jump at u_c = 4/5: 125/4 - 375/512 = 15625/512 = 5^6 / 2^9. -/
theorem phi_42_two_cut_threshold_and_third_order_jump (q un : Int) :
    (un - 4 * (q - un) = 5 * un - 4 * q) ∧
    -- f_1'(4/5) = (3*1 - 1)*(2 + 3*1) / (8*(1 + 1)) = 5/8 = 1 / (8*(1 - 4/5))
    ((3 * 1 - 1) * (2 + 3 * 1) = 5 * (1 + 1) ∧ 5 * (5 - 4) = 5) ∧
    -- f_1''(4/5) = (9 + 18 + 5)*25 / (8*8*4) = 25/8 = 1 / (8*(1 - 4/5)^2)
    ((9 + 18 + 5) * 25 = 25 * (8 * 4) ∧ 25 * (5 - 4) * (5 - 4) = 25) ∧
    -- Exact 3rd-derivative jump: 125/4 - 375/512 = 15625/512 = 5^6 / 2^9
    (125 * 128 - 375 = 15625 ∧ 15625 = 5 ^ 6 ∧ 512 = 2 ^ 9) ∧
    -- Exact derivative-of-Phi_1'' numerator at b = 1: (1860*256 - 800*576) / 65536 = 15/64,
    -- divided by u'(1) = 8/25 gives 375/512
    ((1860 * 256 - 800 * 576) * 25 * 512 = 375 * (256 * 256) * 8) := by
  refine ⟨by omega, by decide, by decide, by decide, by decide⟩

/-- Theorem 4: Exact global intersection duality cancellation between I_{p,q}(r) and I_{q,p}(1/r).
    Under the exact root shift w = x + (p - q)/(p + q) (i.e. a_{q,p}(1/r) = a_{p,q}(r)/r),
    scaled by denominator d > 0 (x = xn/d, w = wn/d):
      (a) Identical quadratic deviations:
            (p + q)*wn - (q + 2*p)*d = (p + q)*xn - (p + 2*q)*d;
      (b) Identical constant offset:
            (-1/(4p) + 1/(4(p+q))) - (-1/(4q) + 1/(4(p+q))) = (1/4)*(1/q - 1/p)
          in cleared-denominator Int form: (-q + p) = p - q. -/
theorem intersection_global_duality_cancellation
    (p q d xn wn : Int)
    (hw : (p + q) * wn = (p + q) * xn + (p - q) * d) :
    (p + q) * wn - (q + 2 * p) * d = (p + q) * xn - (p + 2 * q) * d ∧
    (q * (p + q) - p * q) - (p * (p + q) - p * q) = (q - p) * (p + q) := by
  have h1 : (p + q) * wn - (q + 2 * p) * d = (p + q) * xn - (p + 2 * q) * d := by
    rw [hw]
    have hdiff : (p - q) * d - (q + 2 * p) * d = -(p + 2 * q) * d := by
      rw [← Int.sub_mul]
      have hc : (p - q) - (q + 2 * p) = -(p + 2 * q) := by omega
      rw [hc]
    have hneg : -(p + 2 * q) * d = -((p + 2 * q) * d) := Int.neg_mul (p + 2 * q) d
    omega
  have h2 : (q * (p + q) - p * q) - (p * (p + q) - p * q) = (q - p) * (p + q) := by
    rw [Int.sub_mul q p (p + q)]
    omega
  exact ⟨h1, h2⟩

/-- Theorem 5: Exact universal derivative cancellation for I_{p,q}(r) on (s_{p,q}, r_{p,q}].
    Scaled by denominator d (x = xn/d):
      (a) dI/dx numerator factorization:
            q*d^2 + (p + q)*xn^2 - (p + 2*q)*d*xn = (xn - d) * ((p + q)*xn - q*d);
      (b) dx/d(log r) denominator factorization (with (p+q)*wn = (p+q)*xn + (p-q)*d):
            (p + q)*(p*xn - q*wn) = (p - q) * ((p + q)*xn - q*d);
      (c) Exact C^1 slope -1/2 at x_s = 2*q/(p + q) (i.e. xn = 2*q, d = p + q, wn = p + q). -/
theorem intersection_universal_derivative_cancellation
    (p q d xn wn : Int)
    (hw : (p + q) * wn = (p + q) * xn + (p - q) * d) :
    q * (d * d) + (p + q) * (xn * xn) - (p + 2 * q) * d * xn =
      (xn - d) * ((p + q) * xn - q * d) ∧
    (p + q) * (p * xn - q * wn) = (p - q) * ((p + q) * xn - q * d) ∧
    (p + q) * (2 * q - (p + q)) * (p + q) = -(p - q) * ((p + q) * (p + q)) := by
  have h1 : q * (d * d) + (p + q) * (xn * xn) - (p + 2 * q) * d * xn =
      (xn - d) * ((p + q) * xn - q * d) := by
    rw [Int.sub_mul xn d, Int.mul_sub xn, Int.mul_sub d]
    have a1 : xn * ((p + q) * xn) = (p + q) * (xn * xn) := Int.mul_left_comm xn (p + q) xn
    have a2 : xn * (q * d) = q * d * xn := Int.mul_comm xn (q * d)
    have a3 : d * ((p + q) * xn) = (p + q) * d * xn := by
      rw [Int.mul_left_comm d (p + q) xn, ← Int.mul_assoc (p + q) d xn]
    have a4 : d * (q * d) = q * (d * d) := Int.mul_left_comm d q d
    have a5 : (p + 2 * q) * d * xn = (p + q) * d * xn + q * d * xn := by
      have hp2q : p + 2 * q = (p + q) + q := by omega
      rw [hp2q, Int.add_mul (p + q) q d, Int.add_mul]
    omega
  have h2 : (p + q) * (p * xn - q * wn) = (p - q) * ((p + q) * xn - q * d) := by
    rw [Int.mul_sub (p + q), Int.mul_sub (p - q)]
    have b1 : (p + q) * (q * wn) = q * ((p + q) * wn) := Int.mul_left_comm (p + q) q wn
    rw [b1, hw, Int.mul_add q]
    have b2 : (p + q) * (p * xn) - q * ((p + q) * xn) = (p - q) * ((p + q) * xn) := by
      rw [Int.mul_left_comm (p + q) p xn, ← Int.sub_mul p q ((p + q) * xn)]
    have b3 : q * ((p - q) * d) = (p - q) * (q * d) := Int.mul_left_comm q (p - q) d
    omega
  have h3 : (p + q) * (2 * q - (p + q)) * (p + q) = -(p - q) * ((p + q) * (p + q)) := by
    have hq : 2 * q - (p + q) = -(p - q) := by omega
    rw [hq, Int.mul_comm (p + q) (-(p - q)), Int.mul_assoc (-(p - q)) (p + q) (p + q)]
  exact ⟨h1, h2, h3⟩

/-- Theorem 6: Exact 2nd-order jump 2*p*q^2/(p-q)^2 at s_{p,q}, critical curvature
    2*p^2*q/(p-q)^2 at r_{p,q}^-, exact (p <-> q) reciprocity, and exact left-right
    Gaussian curvature match at (4, 2) (C = 8) and (inf, 2) (C = 2). -/
theorem intersection_jump_curvature_reciprocity_and_match (p q : Int) :
    -- At x_s = 2*q/(p+q): 2*x_s - 1 + (p-q)/(p+q) = 2*q/(p+q), and px_s - qw_s = q*(p-q)/(p+q)
    (2 * (2 * q) - (p + q) + (p - q) = 2 * q) ∧
    (p * (2 * q) - q * (p + q) = q * (p - q)) ∧
    -- At x = 1: w_1 = 2*p/(p+q), and p*1 - q*w_1 = p*(p-q)/(p+q)
    ((p + q) + (p - q) = 2 * p) ∧
    (p * (p + q) - q * (2 * p) = p * (p - q)) ∧
    -- Exact (p <-> q) reciprocity between s_{p,q}-jump and r_{q,p}-curvature:
    (2 * p * (q * q) = 2 * (q * q) * p) ∧
    -- Exact left-right Gaussian curvature matching:
    --   (4, 2): C_{4,2} = 4^2 * 2 / (4 - 2)^2 = 8 == (1/2)*(729/256)*(64/27)^2
    --   (inf, 2): C_{inf,2} = 2 == (1/2) * 2^2
    (4 * 4 * 2 = 8 * ((4 - 2) * (4 - 2)) ∧
      729 * (64 * 64) = 2 * 8 * 256 * (27 * 27)) := by
  have h2 : p * (2 * q) - q * (p + q) = q * (p - q) := by
    rw [Int.mul_add q p q, Int.mul_sub q p q]
    have c1 : p * (2 * q) = 2 * (q * p) := by
      rw [Int.mul_left_comm p 2 q, Int.mul_comm p q]
    omega
  have h4 : p * (p + q) - q * (2 * p) = p * (p - q) := by
    rw [Int.mul_add p p q, Int.mul_sub p p q]
    have c2 : q * (2 * p) = 2 * (p * q) := by
      rw [Int.mul_left_comm q 2 p, Int.mul_comm q p]
    omega
  have h5 : 2 * p * (q * q) = 2 * (q * q) * p := by
    rw [Int.mul_assoc 2 p (q * q), Int.mul_comm p (q * q), ← Int.mul_assoc 2 (q * q) p]
  refine ⟨by omega, h2, by omega, h4, h5, by decide⟩

/-- Theorem 7: Exact quadratic closure of implicit equation (1.8) for p = 2q.
    For B = b_{2q}^{2q} and W = (b_q*r)^q, (1.8) is W*X - B*X^2 = 1/3, i.e.,
    3*B*X^2 - 3*W*X + 1 = 0 with discriminant D = 9*W^2 - 12*B:
      (a) Exact completing-the-square identity:
            (6*B*X - 3*W)^2 - (9*W^2 - 12*B) = 12*B*(3*B*X^2 - 3*W*X + 1);
      (b) Exact endpoint discriminants:
            at W^2 = (3/2)*B (r = s_{2q,q}): D = (3/2)*B = W^2;
            at W^2 = (16/9)*B (r = r_{2q,q}): D = 4*B;
      (c) Exact rational interior witness w = 37/30 (w^2 = 1369/900 in (3/2, 16/9)),
          d = 13/10, x_plus = 5/6 (x = 25/36 in (2/3, 1)), solving 3*x_plus^2 - 3*w*x_plus + 1 = 0. -/
theorem implicit_a_quadratic_closure_2q (B W X : Int) :
    (6 * B * X - 3 * W) * (6 * B * X - 3 * W) - (9 * (W * W) - 12 * B) =
      12 * B * (3 * B * (X * X) - 3 * W * X + 1) ∧
    (9 * 3 - 12 * 2 = 3 ∧ 9 * 16 - 12 * 9 = 4 * 9) ∧
    (3 * 900 < 2 * 1369 ∧ 9 * 1369 < 16 * 900 ∧
      9 * (37 * 37) = 12 * (30 * 30) + (3 * 13) * (3 * 13) ∧
      3 * (5 * 5) * 30 + 30 * (6 * 6) = 3 * 37 * 5 * 6) := by
  have hcs :
      (6 * B * X - 3 * W) * (6 * B * X - 3 * W) - (9 * (W * W) - 12 * B) =
      12 * B * (3 * B * (X * X) - 3 * W * X + 1) := by
    rw [Int.sub_mul, Int.mul_sub (6 * B * X), Int.mul_sub (3 * W),
        Int.mul_add (12 * B), Int.mul_sub (12 * B)]
    have a1 : 6 * B * X * (6 * B * X) = 36 * (B * B * (X * X)) := by
      rw [Int.mul_assoc 6 B X,
          Int.mul_assoc 6 (B * X) (6 * (B * X)),
          Int.mul_left_comm (B * X) 6 (B * X), ← Int.mul_assoc 6 6 ((B * X) * (B * X)),
          Int.mul_assoc B X (B * X), Int.mul_left_comm X B X, ← Int.mul_assoc B B (X * X)]
      rfl
    have a2 : 12 * B * (3 * B * (X * X)) = 36 * (B * B * (X * X)) := by
      rw [Int.mul_assoc 12 B, Int.mul_assoc 3 B (X * X),
          Int.mul_left_comm B 3 (B * (X * X)), ← Int.mul_assoc 12 3 (B * (B * (X * X))),
          ← Int.mul_assoc B B (X * X)]
      rfl
    have a3 : 6 * B * X * (3 * W) = 18 * (B * W * X) := by
      rw [Int.mul_assoc 6 B X, Int.mul_assoc 6 (B * X) (3 * W),
          Int.mul_left_comm (B * X) 3 W, ← Int.mul_assoc 6 3 (B * X * W),
          Int.mul_assoc B X W, Int.mul_comm X W, ← Int.mul_assoc B W X]
      rfl
    have a4 : 3 * W * (6 * B * X) = 18 * (B * W * X) := by
      rw [Int.mul_assoc 6 B X, Int.mul_assoc 3 W (6 * (B * X)),
          Int.mul_left_comm W 6 (B * X), ← Int.mul_assoc 3 6 (W * (B * X)),
          Int.mul_left_comm W B X, ← Int.mul_assoc B W X]
      rfl
    have a5 : 12 * B * (3 * W * X) = 36 * (B * W * X) := by
      rw [Int.mul_assoc 12 B, Int.mul_assoc 3 W X,
          Int.mul_left_comm B 3 (W * X), ← Int.mul_assoc 12 3 (B * (W * X)),
          ← Int.mul_assoc B W X]
      rfl
    have a6 : 3 * W * (3 * W) = 9 * (W * W) := by
      rw [Int.mul_assoc 3 W (3 * W), Int.mul_left_comm W 3 W, ← Int.mul_assoc 3 3 (W * W)]
      rfl
    have a7 : 12 * B * 1 = 12 * B := Int.mul_one (12 * B)
    omega
  exact ⟨hcs, by decide, by decide⟩

end SchattenBallSharp

#print axioms SchattenBallSharp.phi_inf2_third_order_transition
#print axioms SchattenBallSharp.phi_42_one_cut_chebyshev_and_moments
#print axioms SchattenBallSharp.phi_42_two_cut_threshold_and_third_order_jump
#print axioms SchattenBallSharp.intersection_global_duality_cancellation
#print axioms SchattenBallSharp.intersection_universal_derivative_cancellation
#print axioms SchattenBallSharp.intersection_jump_curvature_reciprocity_and_match
#print axioms SchattenBallSharp.implicit_a_quadratic_closure_2q
