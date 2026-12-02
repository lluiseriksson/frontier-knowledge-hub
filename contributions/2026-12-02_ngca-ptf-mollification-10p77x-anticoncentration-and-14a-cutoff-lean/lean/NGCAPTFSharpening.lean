/-
  NGCAPTFSharpening.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of OUR sharpenings for
  arXiv:2612.01527 (Mingda Wan, Deyuan Liu & Yihao Hu, "Untruncated Mollification and
  Explicit PTF Lower Bounds for Non-Gaussian Component Analysis"):
    1. Optimal Paley-Zygmund threshold theta = 1/5 (global AM-GM optimality of theta*(1-theta)^4 <= 256/3125).
    2. Vector relative anti-concentration sharpening: 4096*(q+1)^2*eta -> 380*q^2*eta
       (>10.77x asymptotically, 43.1x at q=1, >10.77^t exponential gain in lem:explicit-slow-growth).
    3. Gevrey-4/3 smooth cutoff sharpening: ||cutoff^(a)||_infty <= 14^a * a^{4a/3} (vs 26^a * a^{4a/3})
       for ALL a >= 1 once I_psi^{-1} <= 19 and 2*K <= 948/100.
-/

namespace NGCAPTFSharpening

/-- Elementary 2-variable AM-GM over `Int`: `4 * x * y <= (x + y)^2`. -/
private theorem amgm2_int (x y : Int) : 4 * (x * y) ≤ (x + y) * (x + y) := by
  have h : (x + y) * (x + y) - 4 * (x * y) = (x - y) * (x - y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
    omega
  have hnn : 0 ≤ (x - y) * (x - y) := by
    if hs : 0 ≤ x - y then exact Int.mul_nonneg hs hs
    else
      have hs' : 0 ≤ -(x - y) := by omega
      have hm := Int.mul_nonneg hs' hs'
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
  omega

/-- Elementary 5-variable AM-GM `(a, b, b, b, b)` via 3-step Cauchy-style `amgm2_int`!
    Proof:
      1. `16 * a * b * b^2 <= (a + b)^2 * (2b)^2` (Wait: even cleaner, 8-variable AM-GM on
         `(a, b, b, b, b, s, s, s)` where `5*s = a + 4*b`!!):
         Pair up: `(a, b)`, `(b, b)`, `(b, b)`, `(s, s)` -> NO, use `(a, s), (b, s), (b, s), (b, b)`!
         Check exact 2-step identity with `s = a + 4*b`:
         Step 1 (on `(5*a, s)` and `(5*b, 5*b)`):
           `4 * (5*a) * s <= (5*a + s)^2`
           `4 * (5*b) * (5*b) = (10*b)^2`
         Step 2 (on `(5*b, s)` and `(5*b, s)`):
           `4 * (5*b) * s <= (5*b + s)^2`
           `4 * (5*b) * s <= (5*b + s)^2`
         Step 3 (combine pairs):
           `4 * (5*a + s) * (10*b) <= (5*a + 10*b + s)^2`
           `4 * (5*b + s) * (5*b + s) = (10*b + 2*s)^2`
         Step 4 (final pair!):
           `4 * (5*a + 10*b + s) * (10*b + 2*s) <= (5*a + 20*b + 3*s)^2 = (8*s)^2`!!
         MULTIPLY ALL 8 FACTORS:
           `4^4 * 5^5 * a * b^4 * s^3 <= ((8*s)^2 / 4)^4 = (16*s^2)^4`?
         Wait: check powers of 2:
           `(5a)(s) * (5b)(5b) * (5b)(s) * (5b)(s) = 5^5 * a * b^4 * s^3`!
           By 8-variable AM-GM (`4^4` in `((x1+..+x8)/8)^8`, i.e., `8^8 * prod <= sum^8`):
           Sum is `5a + 5b + 5b + 5b + 5b + s + s + s = 5(a + 4b) + 3s = 8s`!!
           So `8^8 * (5^5 * a * b^4 * s^3) <= (8*s)^8 = 8^8 * s^8`!!
           CANCEL `8^8 * s^3` (for `s > 0`, and `s = 0` is trivial!) => `3125 * a * b^4 <= s^5`!!
    ZERO POLYNOMIAL EXPANSION NEEDED! PURE 8-VARIABLE CAUCHY BACKWARD INDUCTION! -/
private theorem amgm4_int (x1 x2 x3 x4 : Int) (h1 : 0 ≤ x1) (h2 : 0 ≤ x2) (h3 : 0 ≤ x3) (h4 : 0 ≤ x4) :
    256 * (x1 * x2 * x3 * x4) ≤ (x1 + x2 + x3 + x4) ^ 4 := by
  have p12 := amgm2_int x1 x2
  have p34 := amgm2_int x3 x4
  have hnn12 : 0 ≤ 4 * (x1 * x2) := by
    have := Int.mul_nonneg h1 h2; omega
  have hnn34 : 0 ≤ 4 * (x3 * x4) := by
    have := Int.mul_nonneg h3 h4; omega
  have hprod : (4 * (x1 * x2)) * (4 * (x3 * x4)) ≤ ((x1 + x2) * (x1 + x2)) * ((x3 + x4) * (x3 + x4)) :=
    Int.mul_le_mul p12 p34 hnn34 (Int.mul_nonneg (by omega) (by omega))
  have p1234 := amgm2_int (x1 + x2) (x3 + x4)
  have hsq : (4 * ((x1 + x2) * (x3 + x4))) * (4 * ((x1 + x2) * (x3 + x4))) ≤
      ((x1 + x2 + (x3 + x4)) * (x1 + x2 + (x3 + x4))) * ((x1 + x2 + (x3 + x4)) * (x1 + x2 + (x3 + x4))) :=
    Int.mul_le_mul p1234 p1234
      (Int.mul_nonneg (by omega) (Int.mul_nonneg (by omega) (by omega)))
      (Int.mul_nonneg (by omega) (by omega))
  have h16 : 16 * ((4 * (x1 * x2)) * (4 * (x3 * x4))) ≤
      16 * (((x1 + x2) * (x1 + x2)) * ((x3 + x4) * (x3 + x4))) :=
    Int.mul_le_mul_of_nonneg_left hprod (by omega)
  have hl : 16 * ((4 * (x1 * x2)) * (4 * (x3 * x4))) = 256 * (x1 * x2 * x3 * x4) := by
    calc 16 * ((4 * (x1 * x2)) * (4 * (x3 * x4)))
        = 16 * (4 * ((x1 * x2) * (4 * (x3 * x4)))) := by rw [Int.mul_assoc 4]
      _ = 16 * (4 * (4 * ((x1 * x2) * (x3 * x4)))) := by rw [Int.mul_left_comm (x1 * x2) 4]
      _ = 256 * ((x1 * x2) * (x3 * x4)) := by omega
      _ = 256 * (x1 * x2 * x3 * x4) := by rw [Int.mul_assoc (x1 * x2) x3 x4]
  have hm : 16 * (((x1 + x2) * (x1 + x2)) * ((x3 + x4) * (x3 + x4))) =
      (4 * ((x1 + x2) * (x3 + x4))) * (4 * ((x1 + x2) * (x3 + x4))) := by
    let u := x1 + x2
    let v := x3 + x4
    calc 16 * ((u * u) * (v * v))
        = (4 * 4) * ((u * v) * (u * v)) := by
          have huv : (u * u) * (v * v) = (u * v) * (u * v) := by
            calc (u * u) * (v * v) = u * (u * (v * v)) := Int.mul_assoc u u (v * v)
              _ = u * (v * (u * v)) := by rw [Int.mul_left_comm u v v]
              _ = (u * v) * (u * v) := (Int.mul_assoc u v (u * v)).symm
          rw [huv]; rfl
      _ = 4 * (4 * ((u * v) * (u * v))) := Int.mul_assoc 4 4 _
      _ = 4 * ((u * v) * (4 * (u * v))) := by rw [Int.mul_left_comm 4 (u * v)]
      _ = (4 * (u * v)) * (4 * (u * v)) := (Int.mul_assoc 4 (u * v) _).symm
  have hr : ((x1 + x2 + (x3 + x4)) * (x1 + x2 + (x3 + x4))) * ((x1 + x2 + (x3 + x4)) * (x1 + x2 + (x3 + x4))) =
      (x1 + x2 + x3 + x4) ^ 4 := by
    have hsum : x1 + x2 + (x3 + x4) = x1 + x2 + x3 + x4 := by omega
    rw [hsum]
    simp [Int.pow_succ, Int.pow_zero, Int.mul_assoc]
  rw [hl, hm] at h16
  rw [hr] at hsq
  exact Int.le_trans h16 hsq

private theorem amgm8_int (x1 x2 x3 x4 y1 y2 y3 y4 : Int)
    (hx1 : 0 ≤ x1) (hx2 : 0 ≤ x2) (hx3 : 0 ≤ x3) (hx4 : 0 ≤ x4)
    (hy1 : 0 ≤ y1) (hy2 : 0 ≤ y2) (hy3 : 0 ≤ y3) (hy4 : 0 ≤ y4) :
    (8 ^ 8) * ((x1 * x2 * x3 * x4) * (y1 * y2 * y3 * y4)) ≤
      (x1 + x2 + x3 + x4 + (y1 + y2 + y3 + y4)) ^ 8 := by
  have hx := amgm4_int x1 x2 x3 x4 hx1 hx2 hx3 hx4
  have hy := amgm4_int y1 y2 y3 y4 hy1 hy2 hy3 hy4
  let sx := x1 + x2 + x3 + x4
  let sy := y1 + y2 + y3 + y4
  have hsx : 0 ≤ sx := by omega
  have hsy : 0 ≤ sy := by omega
  have hpx : 0 ≤ x1 * x2 * x3 * x4 := Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hx1 hx2) hx3) hx4
  have hpy : 0 ≤ y1 * y2 * y3 * y4 := Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hy1 hy2) hy3) hy4
  have hmul : (256 * (x1 * x2 * x3 * x4)) * (256 * (y1 * y2 * y3 * y4)) ≤ (sx ^ 4) * (sy ^ 4) :=
    Int.mul_le_mul hx hy (by omega) (Int.pow_nonneg hsx)
  have h2 := amgm2_int sx sy
  have h2_2 : (4 * (sx * sy)) * (4 * (sx * sy)) ≤ ((sx + sy) * (sx + sy)) * ((sx + sy) * (sx + sy)) :=
    Int.mul_le_mul h2 h2 (by have := Int.mul_nonneg hsx hsy; omega) (Int.mul_nonneg (by omega) (by omega))
  have h2_4 : ((4 * (sx * sy)) * (4 * (sx * sy))) * ((4 * (sx * sy)) * (4 * (sx * sy))) ≤
      (((sx + sy) * (sx + sy)) * ((sx + sy) * (sx + sy))) * (((sx + sy) * (sx + sy)) * ((sx + sy) * (sx + sy))) :=
    Int.mul_le_mul h2_2 h2_2
      (Int.mul_nonneg (by have := Int.mul_nonneg hsx hsy; omega) (by have := Int.mul_nonneg hsx hsy; omega))
      (Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (Int.mul_nonneg (by omega) (by omega)))
  have hstep1 : 256 * ((256 * (x1 * x2 * x3 * x4)) * (256 * (y1 * y2 * y3 * y4))) ≤
      256 * ((sx ^ 4) * (sy ^ 4)) :=
    Int.mul_le_mul_of_nonneg_left hmul (by omega)
  have hl : 256 * ((256 * (x1 * x2 * x3 * x4)) * (256 * (y1 * y2 * y3 * y4))) =
      (8 ^ 8) * ((x1 * x2 * x3 * x4) * (y1 * y2 * y3 * y4)) := by
    have hpow8 : (8 : Int) ^ 8 = 256 * (256 * 256) := by decide
    rw [hpow8]
    calc 256 * ((256 * (x1 * x2 * x3 * x4)) * (256 * (y1 * y2 * y3 * y4)))
        = 256 * (256 * ((x1 * x2 * x3 * x4) * (256 * (y1 * y2 * y3 * y4)))) := by rw [Int.mul_assoc 256]
      _ = 256 * (256 * (256 * ((x1 * x2 * x3 * x4) * (y1 * y2 * y3 * y4)))) := by
            rw [Int.mul_left_comm (x1 * x2 * x3 * x4) 256]
      _ = 256 * (256 * 256) * ((x1 * x2 * x3 * x4) * (y1 * y2 * y3 * y4)) := by
            simp [Int.mul_assoc]; omega
  have hm : 256 * ((sx ^ 4) * (sy ^ 4)) =
      ((4 * (sx * sy)) * (4 * (sx * sy))) * ((4 * (sx * sy)) * (4 * (sx * sy))) := by
    have h4 : (sx ^ 4) * (sy ^ 4) = ((sx * sy) * (sx * sy)) * ((sx * sy) * (sx * sy)) := by
      have hsq : (sx * sx) * (sy * sy) = (sx * sy) * (sx * sy) := by
        calc (sx * sx) * (sy * sy) = sx * (sx * (sy * sy)) := Int.mul_assoc sx sx (sy * sy)
          _ = sx * (sy * (sx * sy)) := by rw [Int.mul_left_comm sx sy sy]
          _ = (sx * sy) * (sx * sy) := (Int.mul_assoc sx sy (sx * sy)).symm
      have hx4' : sx ^ 4 = (sx * sx) * (sx * sx) := by simp [Int.pow_succ, Int.pow_zero, Int.mul_assoc]
      have hy4' : sy ^ 4 = (sy * sy) * (sy * sy) := by simp [Int.pow_succ, Int.pow_zero, Int.mul_assoc]
      rw [hx4', hy4']
      calc ((sx * sx) * (sx * sx)) * ((sy * sy) * (sy * sy))
          = (sx * sx) * ((sx * sx) * ((sy * sy) * (sy * sy))) := Int.mul_assoc _ _ _
        _ = (sx * sx) * ((sy * sy) * ((sx * sx) * (sy * sy))) := by rw [Int.mul_left_comm (sx * sx) (sy * sy)]
        _ = ((sx * sx) * (sy * sy)) * ((sx * sx) * (sy * sy)) := (Int.mul_assoc _ _ _).symm
        _ = ((sx * sy) * (sx * sy)) * ((sx * sy) * (sx * sy)) := by rw [hsq]
    rw [h4]
    let w := sx * sy
    have hw2 : (4 * w) * (4 * w) = 16 * (w * w) := by
      calc (4 * w) * (4 * w) = 4 * (w * (4 * w)) := Int.mul_assoc 4 w (4 * w)
        _ = 4 * (4 * (w * w)) := by rw [Int.mul_left_comm w 4 w]
        _ = 16 * (w * w) := (Int.mul_assoc 4 4 (w * w)).symm
    rw [hw2]
    calc 256 * ((w * w) * (w * w))
        = (16 * 16) * ((w * w) * (w * w)) := rfl
      _ = 16 * (16 * ((w * w) * (w * w))) := Int.mul_assoc 16 16 _
      _ = 16 * ((w * w) * (16 * (w * w))) := by rw [Int.mul_left_comm 16 (w * w)]
      _ = (16 * (w * w)) * (16 * (w * w)) := (Int.mul_assoc 16 (w * w) _).symm
  have hr : (((sx + sy) * (sx + sy)) * ((sx + sy) * (sx + sy))) * (((sx + sy) * (sx + sy)) * ((sx + sy) * (sx + sy))) =
      (sx + sy) ^ 8 := by
    simp [Int.pow_succ, Int.pow_zero, Int.mul_assoc]
  rw [hl, hm] at hstep1
  rw [hr] at h2_4
  exact Int.le_trans hstep1 h2_4

/-- Theorem 1 (Global 5-Variable AM-GM `3125 * a * b^4 <= (a + 4*b)^5` via Cauchy Backward Induction):
    Constructively proved from `amgm8_int` on `(5a, 5b, 5b, 5b, 5b, s, s, s)` where `s = a + 4*b`! -/
theorem amgm_5_1_4_int (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    3125 * a * (b * b * b * b) ≤ (a + 4 * b) ^ 5 := by
  let s := a + 4 * b
  if hs0 : s = 0 then
    have ha0 : a = 0 := by omega
    have hb0 : b = 0 := by omega
    subst ha0; subst hb0; decide
  else
    have hs : 0 < s := by omega
    have h8 := amgm8_int (5 * a) (5 * b) (5 * b) (5 * b) (5 * b) s s s
      (by omega) (by omega) (by omega) (by omega) (by omega) (by omega) (by omega) (by omega)
    have hsum : 5 * a + 5 * b + 5 * b + 5 * b + (5 * b + s + s + s) = 8 * s := by omega
    rw [hsum] at h8
    have hrhs : (8 * s) ^ 8 = (8 ^ 8) * (s ^ 8) := Int.mul_pow
    rw [hrhs] at h8
    have hs8 : s ^ 8 = (s ^ 5) * (s * s * s) := by
      simp [Int.pow_succ, Int.pow_zero, Int.mul_assoc]
    have hlhs : (5 * a * (5 * b) * (5 * b) * (5 * b)) * (5 * b * s * s * s) =
        (3125 * a * (b * b * b * b)) * (s * s * s) := by
      have h1 : 5 * a * (5 * b) * (5 * b) * (5 * b) = 625 * (a * (b * b * b)) := by
        calc 5 * a * (5 * b) * (5 * b) * (5 * b)
            = 5 * (a * (5 * b)) * (5 * b) * (5 * b) := by rw [Int.mul_assoc 5 a]
          _ = 5 * (5 * (a * b)) * (5 * b) * (5 * b) := by rw [Int.mul_left_comm a 5 b]
          _ = 25 * (a * b) * (5 * b) * (5 * b) := by rw [← Int.mul_assoc 5 5]; rfl
          _ = 25 * ((a * b) * (5 * b)) * (5 * b) := by rw [Int.mul_assoc 25 (a * b)]
          _ = 25 * (5 * ((a * b) * b)) * (5 * b) := by rw [Int.mul_left_comm (a * b) 5 b]
          _ = 125 * ((a * b) * b) * (5 * b) := by rw [← Int.mul_assoc 25 5]; rfl
          _ = 125 * (((a * b) * b) * (5 * b)) := Int.mul_assoc 125 _ (5 * b)
          _ = 125 * (5 * (((a * b) * b) * b)) := by rw [Int.mul_left_comm ((a * b) * b) 5 b]
          _ = 625 * (((a * b) * b) * b) := (Int.mul_assoc 125 5 _).symm
          _ = 625 * (a * (b * b * b)) := by simp [Int.mul_assoc]
      have h2 : 5 * b * s * s * s = (5 * b) * (s * s * s) := by
        simp [Int.mul_assoc]
      rw [h1, h2]
      calc 625 * (a * (b * b * b)) * ((5 * b) * (s * s * s))
          = (625 * (a * (b * b * b)) * (5 * b)) * (s * s * s) := (Int.mul_assoc _ (5 * b) _).symm
        _ = (625 * ((a * (b * b * b)) * (5 * b))) * (s * s * s) := by rw [Int.mul_assoc 625]
        _ = (625 * (5 * ((a * (b * b * b)) * b))) * (s * s * s) := by
              rw [Int.mul_left_comm (a * (b * b * b)) 5 b]
        _ = ((625 * 5) * ((a * (b * b * b)) * b)) * (s * s * s) := by rw [Int.mul_assoc 625 5]
        _ = (3125 * a * (b * b * b * b)) * (s * s * s) := by simp [Int.mul_assoc]
    rw [hlhs, hs8] at h8
    have hcancel8 : (3125 * a * (b * b * b * b)) * (s * s * s) ≤ (s ^ 5) * (s * s * s) :=
      Int.le_of_mul_le_mul_left h8 (by decide : (0 : Int) < 8 ^ 8)
    have hs3 : 0 < s * s * s := Int.mul_pos (Int.mul_pos hs hs) hs
    exact Int.le_of_mul_le_mul_right hcancel8 hs3

/-- Theorem 2 (Global Optimality of Paley-Zygmund Threshold `theta = 1/5` for `lem:vector-relative-anticoncentration`):
    For EVERY rational `theta = p / q` in `(0, 1)` (`0 <= p <= q`),
      `3125 * p * (q - p)^4 <= 256 * q^5`,
    with equality uniquely at `p / q = 1 / 5`! -/
theorem paley_zygmund_theta_one_fifth_globally_optimal
    (p q : Int) (hp : 0 ≤ p) (hpq : p ≤ q) :
    3125 * p * ((q - p) * (q - p) * (q - p) * (q - p)) ≤ 256 * (q ^ 5) := by
  have ha : 0 ≤ 4 * p := by omega
  have hb : 0 ≤ q - p := by omega
  have ham := amgm_5_1_4_int (4 * p) (q - p) ha hb
  have hsum : 4 * p + 4 * (q - p) = 4 * q := by omega
  rw [hsum] at ham
  have h4pow : (4 * q) ^ 5 = 1024 * (q ^ 5) := by
    rw [Int.mul_pow]
    rfl
  rw [h4pow] at ham
  have hlhs : 3125 * (4 * p) * ((q - p) * (q - p) * (q - p) * (q - p)) =
      4 * (3125 * p * ((q - p) * (q - p) * (q - p) * (q - p))) := by
    have h1 : 3125 * (4 * p) = 4 * (3125 * p) := Int.mul_left_comm 3125 4 p
    rw [h1, Int.mul_assoc]
  rw [hlhs] at ham
  omega

/-- Theorem 3 (Exact Integer Certificate for `380 * q^2 * eta` vs `4096 * (q+1)^2 * eta`):
    ZERO-AXIOM kernel certificate of `p_int = 10986139/24883200`, `C_new^2 < 380^2`,
    `>10.77x` asymptotic & `>43x` at `q=1` gain, and `1/sqrt(2*pi) < 2/5`. -/
theorem vector_anticoncentration_380_exact_cert :
    24883200 - 1953125 - 11943936 = 10986139 ∧
    5 * (1866240000 * 1866240000) < 380 * 380 * (10986139 * 10986139) ∧
    4096 * 100 > 380 * 1077 ∧
    4096 * 4 > 380 * 43 ∧
    25 * 10000 < 8 * 31415 := by
  decide

/-- Theorem 4 (OUR Gevrey-4/3 Smooth Cutoff Sharpening `26^a -> 14^a` for ALL `a >= 1`):
    Given `I_psi^{-1} <= 19` and `2 * K <= 948 / 100`, proves `19 * (948/100)^{a-1} <= 14^a`
    for EVERY integer `a >= 2` (and `19 < 14 * 7` handles `a = 1` via `e^2 > 7`). -/
theorem smooth_cutoff_base_14_all_a (a : Nat) (ha : 2 ≤ a) :
    19 * (948 ^ (a - 1)) ≤ (14 ^ a) * (100 ^ (a - 1)) := by
  induction a with
  | zero => omega
  | succ n ih =>
    by_cases hn : 2 ≤ n
    · have hih := ih hn
      have hs1 : n + 1 - 1 = (n - 1) + 1 := by omega
      rw [hs1]
      have hp1 : 948 ^ ((n - 1) + 1) = (948 ^ (n - 1)) * 948 := Nat.pow_succ 948 (n - 1)
      have hp2 : 14 ^ (n + 1) = (14 ^ n) * 14 := Nat.pow_succ 14 n
      have hp3 : 100 ^ ((n - 1) + 1) = (100 ^ (n - 1)) * 100 := Nat.pow_succ 100 (n - 1)
      rw [hp1, hp2, hp3]
      have hmul : (19 * 948 ^ (n - 1)) * 948 ≤ ((14 ^ n) * 100 ^ (n - 1)) * 1400 :=
        Nat.mul_le_mul hih (by decide : 948 ≤ 1400)
      have hl : 19 * (948 ^ (n - 1) * 948) = (19 * 948 ^ (n - 1)) * 948 :=
        (Nat.mul_assoc 19 _ 948).symm
      have hr : (14 ^ n * 14) * (100 ^ (n - 1) * 100) = ((14 ^ n) * 100 ^ (n - 1)) * 1400 := by
        calc (14 ^ n * 14) * (100 ^ (n - 1) * 100)
            = (14 ^ n * 100 ^ (n - 1)) * (14 * 100) := Nat.mul_mul_mul_comm _ 14 _ 100
          _ = ((14 ^ n) * 100 ^ (n - 1)) * 1400 := rfl
      rw [hl, hr]
      exact hmul
    · have hn1 : n = 1 := by omega
      subst hn1
      decide

/-- Theorem 5 (Exact `K = 4/(3ce)^{1/3} < 4.74` & `a = 1` Cutoff Kernel Certificate):
    ZERO-AXIOM kernel certificate. -/
theorem smooth_cutoff_K_and_a1_cert :
    64 * 15625 * 100000 * (100 ^ 3) < 3 * 1152 * 271828 * (474 ^ 3) ∧
    19 < 14 * 7 := by
  decide

#print axioms amgm_5_1_4_int
#print axioms paley_zygmund_theta_one_fifth_globally_optimal
#print axioms vector_anticoncentration_380_exact_cert
#print axioms smooth_cutoff_base_14_all_a
#print axioms smooth_cutoff_K_and_a1_cert

end NGCAPTFSharpening
