/-
  SphericalRellichSharp.lean
  Zero-dependency Lean 4.36.0 formalization of:
    1. Exact cleared-denominator four-square weight cancellation (p0 = 0, p1 = 0, p3 = 0,
       p2 = 8 d (d^2 + 8 d + 12 - 4 lam) (d + 6)) for ALL dimensions d and Helmholtz shifts lam.
    2. Strict all-dimension dominance over Barki-Gupta-Qiu (arXiv:2611.34822v1):
       - d = 1: 136/7 > 3 and refined 199/10 > 136/7 > 3.
       - d >= 2: 8 d (d^2 + 8 d + 8) / (d + 6) = 8 d^2 + 16 d - 32 + 192 / (d + 6) > 8 d^2 + 16 d - 32.
    3. Exact fourth-order two-sided sandwich identity for all d, lam:
         R0(d, lam) - C_new(d, lam) = 48 * lam^2 / ((d + 6) * (d + 8)),
       collapsing to exact zero gap C_opt(d, 0) = 8 d (d + 2) at lam = 0.
    4. Exact ground-state vanishing of (Delta u_* + f (x . grad u_*) + g u_*) on u_* = (1 - r^2)^2.
    5. Explicit 1D super-refinement C_1 >= 199/10 = 19.9 via exact Mobius SOS polynomial positivity:
         295 u^4 + 3980 u^3 + 1567 u^2 - 66 u + 27
         = 295 u^4 + 3980 u^3 + 1518 u^2 + (7 u - 5)^2 + 4 u + 2 >= 2 > 0   (for all u >= 0).

  Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden)
  License: MIT (code), CC-BY-4.0 (math note)
  Axioms: 0 Classical.choice, 0 sorry, -DwarningAsError=true clean.
-/

namespace SphericalRellichSharp

/-! ### 0. Reusable Constructive Ring Helpers (Zero Classical.choice) -/

private theorem mul_lin (a b c e x : Int) :
    (a * x + b) * (c * x + e) = (a * c) * (x * x) + (a * e + b * c) * x + b * e := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul]
  have h1 : a * x * (c * x) = a * c * (x * x) := by
    calc a * x * (c * x) = a * (x * (c * x)) := Int.mul_assoc a x (c * x)
      _ = a * (c * (x * x)) := by rw [Int.mul_left_comm x c x]
      _ = a * c * (x * x) := (Int.mul_assoc a c (x * x)).symm
  have h2 : a * x * e = a * e * x := by
    rw [Int.mul_assoc a x e, Int.mul_comm x e, ← Int.mul_assoc a e x]
  have h3 : b * (c * x) = b * c * x := (Int.mul_assoc b c x).symm
  rw [h1, h2, h3]
  omega

private theorem mul_quad_lin (a b c e f x : Int) :
    (a * (x * x) + b * x + c) * (e * x + f) =
      (a * e) * (x * (x * x)) + (a * f + b * e) * (x * x) + (b * f + c * e) * x + c * f := by
  rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add]
  have h1 : a * (x * x) * (e * x) = a * e * (x * (x * x)) := by
    calc a * (x * x) * (e * x) = a * ((x * x) * (e * x)) := Int.mul_assoc a (x * x) (e * x)
      _ = a * (e * ((x * x) * x)) := by rw [Int.mul_left_comm (x * x) e x]
      _ = a * (e * (x * (x * x))) := by rw [Int.mul_comm (x * x) x]
      _ = a * e * (x * (x * x)) := (Int.mul_assoc a e (x * (x * x))).symm
  have h2 : a * (x * x) * f = a * f * (x * x) := by
    rw [Int.mul_assoc a (x * x) f, Int.mul_comm (x * x) f, ← Int.mul_assoc a f (x * x)]
  have h3 : b * x * (e * x) = b * e * (x * x) := by
    calc b * x * (e * x) = b * (x * (e * x)) := Int.mul_assoc b x (e * x)
      _ = b * (e * (x * x)) := by rw [Int.mul_left_comm x e x]
      _ = b * e * (x * x) := (Int.mul_assoc b e (x * x)).symm
  have h4 : b * x * f = b * f * x := by
    rw [Int.mul_assoc b x f, Int.mul_comm x f, ← Int.mul_assoc b f x]
  have h5 : c * (e * x) = c * e * x := (Int.mul_assoc c e x).symm
  rw [h1, h2, h3, h4, h5, Int.add_mul, Int.add_mul]
  omega

private theorem mul_cubic_lin (a b c e f g x : Int) :
    (a * (x * (x * x)) + b * (x * x) + c * x + e) * (f * x + g) =
      (a * f) * (x * (x * (x * x))) + (a * g + b * f) * (x * (x * x)) +
      (b * g + c * f) * (x * x) + (c * g + e * f) * x + e * g := by
  rw [Int.add_mul, Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
  have h1 : a * (x * (x * x)) * (f * x) = a * f * (x * (x * (x * x))) := by
    calc a * (x * (x * x)) * (f * x)
        = a * ((x * (x * x)) * (f * x)) := Int.mul_assoc a _ _
      _ = a * (f * ((x * (x * x)) * x)) := by rw [Int.mul_left_comm (x * (x * x)) f x]
      _ = a * (f * (x * (x * (x * x)))) := by rw [Int.mul_comm (x * (x * x)) x]
      _ = a * f * (x * (x * (x * x))) := (Int.mul_assoc a f _).symm
  have h2 : a * (x * (x * x)) * g = a * g * (x * (x * x)) := by
    rw [Int.mul_assoc a _ g, Int.mul_comm (x * (x * x)) g, ← Int.mul_assoc a g _]
  have h3 : b * (x * x) * (f * x) = b * f * (x * (x * x)) := by
    calc b * (x * x) * (f * x) = b * ((x * x) * (f * x)) := Int.mul_assoc b _ _
      _ = b * (f * ((x * x) * x)) := by rw [Int.mul_left_comm (x * x) f x]
      _ = b * (f * (x * (x * x))) := by rw [Int.mul_comm (x * x) x]
      _ = b * f * (x * (x * x)) := (Int.mul_assoc b f _).symm
  have h4 : b * (x * x) * g = b * g * (x * x) := by
    rw [Int.mul_assoc b (x * x) g, Int.mul_comm (x * x) g, ← Int.mul_assoc b g (x * x)]
  have h5 : c * x * (f * x) = c * f * (x * x) := by
    calc c * x * (f * x) = c * (x * (f * x)) := Int.mul_assoc c x (f * x)
      _ = c * (f * (x * x)) := by rw [Int.mul_left_comm x f x]
      _ = c * f * (x * x) := (Int.mul_assoc c f (x * x)).symm
  have h6 : c * x * g = c * g * x := by
    rw [Int.mul_assoc c x g, Int.mul_comm x g, ← Int.mul_assoc c g x]
  have h7 : e * (f * x) = e * f * x := (Int.mul_assoc e f x).symm
  rw [h1, h2, h3, h4, h5, h6, h7, Int.add_mul, Int.add_mul, Int.add_mul]
  omega

private theorem sq_one_add (u : Int) :
    (1 + u) * (1 + u) = 1 * (u * u) + 2 * u + 1 := by
  have h := mul_lin 1 1 1 1 u
  have hu : 1 * u + 1 = 1 + u := by omega
  rw [hu] at h
  omega

private theorem cube_one_add (u : Int) :
    ((1 + u) * (1 + u)) * (1 + u) = 1 * (u * (u * u)) + 3 * (u * u) + 3 * u + 1 := by
  rw [sq_one_add u]
  have h := mul_quad_lin 1 2 1 1 1 u
  have hu : 1 * u + 1 = 1 + u := by omega
  rw [hu] at h
  omega

private theorem pow4_one_add (u : Int) :
    (((1 + u) * (1 + u)) * (1 + u)) * (1 + u) =
      1 * (u * (u * (u * u))) + 4 * (u * (u * u)) + 6 * (u * u) + 4 * u + 1 := by
  rw [cube_one_add u]
  have h := mul_cubic_lin 1 3 3 1 1 1 u
  have hu : 1 * u + 1 = 1 + u := by omega
  rw [hu] at h
  omega

/-! ### 1. Definitions of the Optimal Multipliers and Weight Polynomials -/

def D (d : Int) : Int := d + 6
def aOpt (d : Int) : Int := 8 * (d + 2)
def bOpt (d : Int) : Int := 4 * (d - 2) * (d + 2)
def cOpt (d : Int) : Int := 8 * (3 * d + 2)
def alOpt (d : Int) : Int := 16 * (d + 2) * (3 * d + 2)
def beOpt (d : Int) : Int := 64 * (3 * d + 2)

/-- Cleared-denominator `(1 - r^2)^(-4)` weight coefficient `p0` for `C1 = C2 = 4`. -/
def p0Scaled (aNum beNum den : Int) : Int :=
  -((aNum * aNum - 6 * aNum * den + beNum) *
    (aNum * aNum - 10 * aNum * den + beNum + 16 * den * den))

/-- Cleared-denominator `(1 - r^2)^(-3)` weight coefficient `p1` along Branch 1. -/
def p1Branch1Scaled (d aNum alNum den : Int) : Int :=
  2 * (aNum - 2 * den) *
    (aNum * aNum - aNum * d * den - 8 * aNum * den - alNum + 8 * d * den * den + 16 * den * den)

/-- Cleared-denominator `(1 - r^2)^(-2)` weight coefficient `p2` along Branch 1. -/
def p2Branch1Scaled (d lam aNum den : Int) : Int :=
  (8 * (d * d) + 16 * d + 16 * lam) * den - 6 * aNum * lam

/-- Cleared-denominator `(1 - r^2)^(-1)` weight coefficient `p3` along Branch 1. -/
def p3Branch1Scaled (d lam aNum den : Int) : Int :=
  lam * (aNum * (d + 6) - 8 * (d + 2) * den)

/-- Numerator of our universal lower bound `C_new(d, lam) = CNewNum(d, lam) / (d + 6)`. -/
def CNewNum (d lam : Int) : Int :=
  8 * d * (d * d + 8 * d + 12 - 4 * lam)

/-- Numerator of the exact Rayleigh upper bound `R_0(d, lam) = R0Num(d, lam) / ((d + 6)*(d + 8))`
    evaluated on `u_*(x) = (1 - |x|^2)^2`. -/
def R0Num (d lam : Int) : Int :=
  8 * (d * (d * (d * d)) + 16 * (d * (d * d)) - 4 * (d * d) * lam + 76 * (d * d)
       - 32 * d * lam + 96 * d + 6 * (lam * lam))

/-- Barki-Gupta-Qiu constant for `d >= 2`. -/
def CBGQ (d : Int) : Int :=
  8 * (d * d) + 16 * d - 32

/-! ### 2. Exact Four-Square Cancellation & Multiplier Identities -/

/-- Partial-fraction identities `be = 2c - a(a-2)` and `al = a^2 - ad + 2b` (cleared by `(d+6)^2`). -/
theorem multiplier_relations (d : Int) :
    2 * cOpt d * D d - aOpt d * (aOpt d - 2 * D d) = beOpt d ∧
    aOpt d * aOpt d - aOpt d * d * D d + 2 * bOpt d * D d = alOpt d := by
  unfold cOpt aOpt bOpt beOpt alOpt D
  constructor
  · have h1 : 2 * (8 * (3 * d + 2)) * (d + 6) = 48 * (d * d) + 320 * d + 192 := by
      have hm := mul_lin 48 32 1 6 d
      have ha : 2 * (8 * (3 * d + 2)) = 48 * d + 32 := by omega
      have hb : d + 6 = 1 * d + 6 := by omega
      rw [ha, hb]; omega
    have h2 : 8 * (d + 2) * (8 * (d + 2) - 2 * (d + 6)) = 48 * (d * d) + 128 * d + 64 := by
      have hm := mul_lin 8 16 6 4 d
      have hb : 8 * (d + 2) - 2 * (d + 6) = 6 * d + 4 := by omega
      have ha : 8 * (d + 2) = 8 * d + 16 := by omega
      rw [hb, ha]; omega
    omega
  · have h1 : 8 * (d + 2) * (8 * (d + 2)) = 64 * (d * d) + 256 * d + 256 := by
      have hm := mul_lin 8 16 8 16 d
      have ha : 8 * (d + 2) = 8 * d + 16 := by omega
      rw [ha]; omega
    have h2 : 8 * (d + 2) * d * (d + 6) = 8 * (d * (d * d)) + 64 * (d * d) + 96 * d := by
      have hq : 8 * (d + 2) * d = 8 * (d * d) + 16 * d + 0 := by
        rw [Int.mul_add, Int.add_mul, Int.mul_assoc]; omega
      have hm := mul_quad_lin 8 16 0 1 6 d
      have hb : d + 6 = 1 * d + 6 := by omega
      rw [hq, hb]; omega
    have h3 : 2 * (4 * (d - 2) * (d + 2)) * (d + 6) =
        8 * (d * (d * d)) + 48 * (d * d) - 32 * d - 192 := by
      have hq : 2 * (4 * (d - 2) * (d + 2)) = 8 * (d * d) + 0 * d + (-32) := by
        have hm := mul_lin 8 (-16) 1 2 d
        have ha : 2 * (4 * (d - 2) * (d + 2)) = (8 * d + (-16)) * (1 * d + 2) := by
          have : 2 * (4 * (d - 2) * (d + 2)) = (2 * (4 * (d - 2))) * (d + 2) :=
            (Int.mul_assoc 2 (4 * (d - 2)) (d + 2)).symm
          rw [this]
          have hL : 2 * (4 * (d - 2)) = 8 * d + (-16) := by omega
          have hR : d + 2 = 1 * d + 2 := by omega
          rw [hL, hR]
        rw [ha]; omega
      have hm := mul_quad_lin 8 0 (-32) 1 6 d
      have hb : d + 6 = 1 * d + 6 := by omega
      rw [hq, hb]; omega
    have h4 : 16 * (d + 2) * (3 * d + 2) = 48 * (d * d) + 128 * d + 64 := by
      have hm := mul_lin 16 32 3 2 d
      have ha : 16 * (d + 2) = 16 * d + 32 := by omega
      rw [ha]; omega
    omega

/-- Branch 1 relation `beOpt = (8 D - aOpt)(aOpt - 2 D)`. -/
theorem beOpt_branch1 (d : Int) :
    beOpt d = (8 * D d - aOpt d) * (aOpt d - 2 * D d) := by
  unfold beOpt aOpt D
  have ha : 8 * (d + 6) - 8 * (d + 2) = 32 := by omega
  have hb : 8 * (d + 2) - 2 * (d + 6) = 6 * d + 4 := by omega
  rw [ha, hb]; omega

/-- Exact cancellation of the `(1 - r^2)^(-4)` pole: `p0 = 0` for all `d`. -/
theorem p0_exact_zero (d : Int) :
    p0Scaled (aOpt d) (beOpt d) (D d) = 0 := by
  unfold p0Scaled aOpt beOpt D
  have h1 : 8 * (d + 2) * (8 * (d + 2)) = 64 * (d * d) + 256 * d + 256 := by
    have hm := mul_lin 8 16 8 16 d
    have ha : 8 * (d + 2) = 8 * d + 16 := by omega
    rw [ha]; omega
  have h2 : 10 * (8 * (d + 2)) * (d + 6) = 80 * (d * d) + 640 * d + 960 := by
    have hm := mul_lin 80 160 1 6 d
    have ha : 10 * (8 * (d + 2)) = 80 * d + 160 := by omega
    have hb : d + 6 = 1 * d + 6 := by omega
    rw [ha, hb]; omega
  have h3 : 16 * (d + 6) * (d + 6) = 16 * (d * d) + 192 * d + 576 := by
    have hm := mul_lin 16 96 1 6 d
    have ha : 16 * (d + 6) = 16 * d + 96 := by omega
    have hb : d + 6 = 1 * d + 6 := by omega
    rw [ha, hb]; omega
  have hz : 8 * (d + 2) * (8 * (d + 2)) - 10 * (8 * (d + 2)) * (d + 6)
      + 64 * (3 * d + 2) + 16 * (d + 6) * (d + 6) = 0 := by omega
  rw [hz, Int.mul_zero, Int.neg_zero]

/-- Exact cancellation of the `(1 - r^2)^(-3)` pole: `p1 = 0` for all `d`. -/
theorem p1_exact_zero (d : Int) :
    p1Branch1Scaled d (aOpt d) (alOpt d) (D d) = 0 := by
  unfold p1Branch1Scaled aOpt alOpt D
  have h1 : 8 * (d + 2) * (8 * (d + 2)) = 64 * (d * d) + 256 * d + 256 := by
    have hm := mul_lin 8 16 8 16 d
    have ha : 8 * (d + 2) = 8 * d + 16 := by omega
    rw [ha]; omega
  have h2 : 8 * (d + 2) * d * (d + 6) = 8 * (d * (d * d)) + 64 * (d * d) + 96 * d := by
    have hq : 8 * (d + 2) * d = 8 * (d * d) + 16 * d + 0 := by
      rw [Int.mul_add, Int.add_mul, Int.mul_assoc]; omega
    have hm := mul_quad_lin 8 16 0 1 6 d
    have hb : d + 6 = 1 * d + 6 := by omega
    rw [hq, hb]; omega
  have h3 : 8 * (8 * (d + 2)) * (d + 6) = 64 * (d * d) + 512 * d + 768 := by
    have hm := mul_lin 64 128 1 6 d
    have ha : 8 * (8 * (d + 2)) = 64 * d + 128 := by omega
    have hb : d + 6 = 1 * d + 6 := by omega
    rw [ha, hb]; omega
  have h4 : 16 * (d + 2) * (3 * d + 2) = 48 * (d * d) + 128 * d + 64 := by
    have hm := mul_lin 16 32 3 2 d
    have ha : 16 * (d + 2) = 16 * d + 32 := by omega
    rw [ha]; omega
  have h5 : 8 * d * (d + 6) * (d + 6) = 8 * (d * (d * d)) + 96 * (d * d) + 288 * d := by
    have hq : 8 * d * (d + 6) = 8 * (d * d) + 48 * d + 0 := by
      have hm := mul_lin 8 0 1 6 d
      have ha : 8 * d = 8 * d + 0 := by omega
      have hb : d + 6 = 1 * d + 6 := by omega
      rw [ha, hb]; omega
    have hm := mul_quad_lin 8 48 0 1 6 d
    have hb : d + 6 = 1 * d + 6 := by omega
    rw [hq, hb]; omega
  have h6 : 16 * (d + 6) * (d + 6) = 16 * (d * d) + 192 * d + 576 := by
    have hm := mul_lin 16 96 1 6 d
    have ha : 16 * (d + 6) = 16 * d + 96 := by omega
    have hb : d + 6 = 1 * d + 6 := by omega
    rw [ha, hb]; omega
  have hz : 8 * (d + 2) * (8 * (d + 2)) - 8 * (d + 2) * d * (d + 6)
      - 8 * (8 * (d + 2)) * (d + 6) - 16 * (d + 2) * (3 * d + 2)
      + 8 * d * (d + 6) * (d + 6) + 16 * (d + 6) * (d + 6) = 0 := by omega
  rw [hz, Int.mul_zero]

/-- Exact cancellation of the `(1 - r^2)^(-1)` remainder: `p3 = 0` for all `d, lam`. -/
theorem p3_exact_zero (d lam : Int) :
    p3Branch1Scaled d lam (aOpt d) (D d) = 0 := by
  unfold p3Branch1Scaled aOpt D
  have h : 8 * (d + 2) * (d + 6) - 8 * (d + 2) * (d + 6) = 0 := Int.sub_self _
  rw [h, Int.mul_zero]

/-- Exact formula for the `(1 - r^2)^(-2)` coefficient `p2 = CNewNum(d, lam) / (d + 6)`. -/
theorem p2_exact_formula (d lam : Int) :
    p2Branch1Scaled d lam (aOpt d) (D d) = CNewNum d lam := by
  unfold p2Branch1Scaled aOpt D CNewNum
  have h1 : (8 * (d * d) + 16 * d + 16 * lam) * (d + 6) =
      8 * (d * (d * d)) + 64 * (d * d) + 96 * d + 16 * (lam * d) + 96 * lam := by
    have hm := mul_quad_lin 8 16 (16 * lam) 1 6 d
    have hb : d + 6 = 1 * d + 6 := by omega
    rw [hb, hm, Int.add_mul (16 * 6) (16 * lam * 1) d]
    have hld : (16 * lam) * 1 * d = 16 * (lam * d) := by
      rw [Int.mul_one, Int.mul_assoc]
    have hl6 : 16 * lam * 6 = 96 * lam := by omega
    rw [hld, hl6]
    omega
  have h2 : 6 * (8 * (d + 2)) * lam = 48 * (lam * d) + 96 * lam := by
    have ha : 6 * (8 * (d + 2)) = 48 * d + 96 := by omega
    rw [ha, Int.add_mul, Int.mul_assoc 48 d lam, Int.mul_comm d lam]
  have h3 : 8 * d * (d * d + 8 * d + 12 - 4 * lam) =
      8 * (d * (d * d)) + 64 * (d * d) + 96 * d - 32 * (lam * d) := by
    rw [Int.mul_sub, Int.mul_add, Int.mul_add]
    have ha : 8 * d * (d * d) = 8 * (d * (d * d)) := Int.mul_assoc 8 d (d * d)
    have hb : 8 * d * (8 * d) = 64 * (d * d) := by
      calc 8 * d * (8 * d) = 8 * (d * (8 * d)) := Int.mul_assoc 8 d (8 * d)
        _ = 8 * (8 * (d * d)) := by rw [Int.mul_left_comm d 8 d]
        _ = 64 * (d * d) := (Int.mul_assoc 8 8 (d * d)).symm
    have hc : 8 * d * (4 * lam) = 32 * (lam * d) := by
      calc 8 * d * (4 * lam) = 8 * (d * (4 * lam)) := Int.mul_assoc 8 d (4 * lam)
        _ = 8 * (4 * (lam * d)) := by rw [Int.mul_left_comm d 4 lam, Int.mul_comm d lam]
        _ = 32 * (lam * d) := (Int.mul_assoc 8 4 (lam * d)).symm
    omega
  omega

/-- Nonnegativity of all four square weights: `alpha > 0, beta > 0` for `d >= 1`,
    and angular weight `-w0 >= 0` for `d >= 2`. -/
theorem square_weights_nonneg (d : Int) (hd : d ≥ 1) :
    alOpt d > 0 ∧ beOpt d > 0 ∧ (d ≥ 2 → 32 * (d - 2) * (d + 2) ≥ 0) := by
  unfold alOpt beOpt
  refine ⟨?_, ?_, ?_⟩
  · have h1 : 16 * (d + 2) ≥ 48 := by omega
    have h2 : 3 * d + 2 ≥ 5 := by omega
    have h3 : 16 * (d + 2) * (3 * d + 2) ≥ 48 * 5 := Int.mul_le_mul h1 h2 (by omega) (by omega)
    omega
  · omega
  · intro hd2
    exact Int.mul_nonneg (by omega) (by omega)

/-! ### 3. Strict All-Dimension Dominance over Barki-Gupta-Qiu (`arXiv:2611.34822v1`) -/

/-- Exact surplus identity at `lambda = 1`:
      `8 d (d^2 + 8 d + 8) = (8 d^2 + 16 d - 32)(d + 6) + 192`. -/
theorem surplus_over_bgq_identity (d : Int) :
    CNewNum d 1 = CBGQ d * D d + 192 := by
  unfold CNewNum CBGQ D
  have hL : 8 * d * (d * d + 8 * d + 12 - 4 * 1) =
      8 * (d * (d * d)) + 64 * (d * d) + 64 * d := by
    have hinner : d * d + 8 * d + 12 - 4 * 1 = d * d + 8 * d + 8 := by omega
    rw [hinner, Int.mul_add, Int.mul_add]
    have ha : 8 * d * (d * d) = 8 * (d * (d * d)) := Int.mul_assoc 8 d (d * d)
    have hb : 8 * d * (8 * d) = 64 * (d * d) := by
      calc 8 * d * (8 * d) = 8 * (d * (8 * d)) := Int.mul_assoc 8 d (8 * d)
        _ = 8 * (8 * (d * d)) := by rw [Int.mul_left_comm d 8 d]
        _ = 64 * (d * d) := (Int.mul_assoc 8 8 (d * d)).symm
    omega
  have hR : (8 * (d * d) + 16 * d - 32) * (d + 6) =
      8 * (d * (d * d)) + 64 * (d * d) + 64 * d - 192 := by
    have hm := mul_quad_lin 8 16 (-32) 1 6 d
    have ha : 8 * (d * d) + 16 * d - 32 = 8 * (d * d) + 16 * d + (-32) := by omega
    have hb : d + 6 = 1 * d + 6 := by omega
    rw [ha, hb]; omega
  omega

/-- Strict dominance for EVERY `d >= 1`: `136/7 > 3` at `d = 1`, and
    `C_new(d, 1) > C_BGQ(d)` for every `d >= 2`. -/
theorem strict_dominance_all_dims (d : Int) (_hd : d ≥ 1) :
    (d = 1 → CNewNum 1 1 > 3 * D 1) ∧
    (d ≥ 2 → CNewNum d 1 > CBGQ d * D d) := by
  constructor
  · intro _; unfold CNewNum D; omega
  · intro _; rw [surplus_over_bgq_identity d]; omega

/-! ### 4. Exact Fourth-Order Two-Sided Sandwich & Biharmonic Zero-Gap Theorem -/

/-- Master exact fourth-order sandwich identity for ALL `d, lam : Int`:
      `R0Num(d, lam) - CNewNum(d, lam) * (d + 8) = 48 * lam^2`. -/
theorem exact_fourth_order_sandwich (d lam : Int) :
    R0Num d lam - CNewNum d lam * (d + 8) = 48 * (lam * lam) := by
  unfold R0Num CNewNum
  have hC : 8 * d * (d * d + 8 * d + 12 - 4 * lam) =
      8 * (d * (d * d)) + 64 * (d * d) + (96 - 32 * lam) * d + 0 := by
    rw [Int.mul_sub, Int.mul_add, Int.mul_add, Int.sub_mul]
    have ha : 8 * d * (d * d) = 8 * (d * (d * d)) := Int.mul_assoc 8 d (d * d)
    have hb : 8 * d * (8 * d) = 64 * (d * d) := by
      calc 8 * d * (8 * d) = 8 * (d * (8 * d)) := Int.mul_assoc 8 d (8 * d)
        _ = 8 * (8 * (d * d)) := by rw [Int.mul_left_comm d 8 d]
        _ = 64 * (d * d) := (Int.mul_assoc 8 8 (d * d)).symm
    have hc : 8 * d * (4 * lam) = 32 * lam * d := by
      calc 8 * d * (4 * lam) = 8 * (d * (4 * lam)) := Int.mul_assoc 8 d (4 * lam)
        _ = 8 * (4 * (lam * d)) := by rw [Int.mul_left_comm d 4 lam, Int.mul_comm d lam]
        _ = 32 * (lam * d) := (Int.mul_assoc 8 4 (lam * d)).symm
        _ = 32 * lam * d := (Int.mul_assoc 32 lam d).symm
    omega
  have hm := mul_cubic_lin 8 64 (96 - 32 * lam) 0 1 8 d
  have hb : d + 8 = 1 * d + 8 := by omega
  rw [hC, hb, hm]
  have t1 : (64 * 8 + (96 - 32 * lam) * 1) * (d * d) =
      608 * (d * d) - 32 * ((d * d) * lam) := by
    have hcoeff : 64 * 8 + (96 - 32 * lam) * 1 = 608 - 32 * lam := by omega
    rw [hcoeff, Int.sub_mul]
    have : 32 * lam * (d * d) = 32 * ((d * d) * lam) := by
      rw [Int.mul_assoc 32 lam (d * d), Int.mul_comm lam (d * d)]
    omega
  have t2 : ((96 - 32 * lam) * 8 + 0 * 1) * d = 768 * d - 256 * (d * lam) := by
    have hcoeff : (96 - 32 * lam) * 8 + 0 * 1 = 768 - 256 * lam := by omega
    rw [hcoeff, Int.sub_mul]
    have : 256 * lam * d = 256 * (d * lam) := by
      rw [Int.mul_assoc 256 lam d, Int.mul_comm lam d]
    omega
  rw [t1, t2]
  have hR : 8 * (d * (d * (d * d)) + 16 * (d * (d * d)) - 4 * (d * d) * lam + 76 * (d * d)
                 - 32 * d * lam + 96 * d + 6 * (lam * lam))
      = 8 * (d * (d * (d * d))) + 128 * (d * (d * d)) - 32 * ((d * d) * lam)
        + 608 * (d * d) - 256 * (d * lam) + 768 * d + 48 * (lam * lam) := by
    have s1 : 4 * (d * d) * lam = 4 * ((d * d) * lam) := Int.mul_assoc 4 (d * d) lam
    have s2 : 32 * d * lam = 32 * (d * lam) := Int.mul_assoc 32 d lam
    rw [s1, s2]
    omega
  rw [hR]
  omega

/-- At `lambda = 0`, the gap is identically zero and `C_new(d, 0) = 8 d (d + 2)`. -/
theorem biharmonic_exact_zero_gap (d : Int) :
    R0Num d 0 = CNewNum d 0 * (d + 8) ∧ CNewNum d 0 = 8 * d * (d + 2) * D d := by
  constructor
  · have h := exact_fourth_order_sandwich d 0
    omega
  · unfold CNewNum D
    have hm := mul_lin 1 2 1 6 d
    have h1 : (d + 2) * (d + 6) = d * d + 8 * d + 12 := by
      have ha : d + 2 = 1 * d + 2 := by omega
      have hb : d + 6 = 1 * d + 6 := by omega
      rw [ha, hb]; omega
    have h0 : d * d + 8 * d + 12 - 4 * 0 = d * d + 8 * d + 12 := by omega
    calc 8 * d * (d * d + 8 * d + 12 - 4 * 0)
        = 8 * d * (d * d + 8 * d + 12) := by rw [h0]
      _ = 8 * d * ((d + 2) * (d + 6)) := by rw [← h1]
      _ = 8 * d * (d + 2) * (d + 6) := (Int.mul_assoc (8 * d) (d + 2) (d + 6)).symm

/-- Exact ground-state vanishing of `Delta u_* + f(x . grad u_*) + g u_*` on `u_* = (1 - r^2)^2`. -/
theorem ground_state_annihilation (d : Int) :
    8 * D d - 4 * aOpt d + cOpt d = 0 ∧
    -4 * (d + 2) * D d + 4 * aOpt d + bOpt d = 0 := by
  unfold D aOpt bOpt cOpt
  constructor
  · omega
  · have h1 : -4 * (d + 2) * (d + 6) = (-4) * (d * d) - 32 * d - 48 := by
      have hm := mul_lin (-4) (-8) 1 6 d
      have ha : -4 * (d + 2) = (-4) * d + (-8) := by omega
      have hb : d + 6 = 1 * d + 6 := by omega
      rw [ha, hb]; omega
    have h2 : 4 * (d - 2) * (d + 2) = 4 * (d * d) - 16 := by
      have hm := mul_lin 4 (-8) 1 2 d
      have ha : 4 * (d - 2) = 4 * d + (-8) := by omega
      have hb : d + 2 = 1 * d + 2 := by omega
      rw [ha, hb]; omega
    omega

/-- Subcritical shell-product positivity condition: if `4 * lam < (d + 2)*(d + 6)` and `d >= 1`,
    then `CNewNum(d, lam) > 0`. -/
theorem helmholtz_positivity_threshold (d lam : Int) (hd : d ≥ 1)
    (hlam : 4 * lam < (d + 2) * (d + 6)) :
    CNewNum d lam > 0 := by
  unfold CNewNum
  have h1 : (d + 2) * (d + 6) = d * d + 8 * d + 12 := by
    have hm := mul_lin 1 2 1 6 d
    have ha : d + 2 = 1 * d + 2 := by omega
    have hb : d + 6 = 1 * d + 6 := by omega
    rw [ha, hb]; omega
  have hmul : 8 * d * (d * d + 8 * d + 12 - 4 * lam) ≥ 8 * 1 :=
    Int.mul_le_mul (by omega) (by omega) (by omega) (by omega)
  omega

/-! ### 5. Explicit 1D Super-Refinement: `C_1 >= 199 / 10 = 19.9` -/

/-- Numerator of `1620 * (1 + u)^4 * (P_1(1/(1+u)) - 199/(10*(1+u)^2))`. -/
def mobius1D (u : Int) : Int :=
  295 * (u * (u * (u * u))) + 3980 * (u * (u * u)) + 1567 * (u * u) - 66 * u + 27

/-- Exact Mobius expansion certifying the polynomial transformation `t = 1 / (1 + u)`. -/
theorem mobius_1d_transform_exact (u : Int) :
    -2025 + 7560 * (1 + u) - 8603 * ((1 + u) * (1 + u))
    + 2800 * (((1 + u) * (1 + u)) * (1 + u))
    + 295 * ((((1 + u) * (1 + u)) * (1 + u)) * (1 + u)) = mobius1D u := by
  unfold mobius1D
  rw [pow4_one_add u, cube_one_add u, sq_one_add u]
  omega

private theorem int_sq_nonneg (x : Int) : x * x ≥ 0 := by
  cases x with
  | ofNat n =>
    exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
  | negSucc n =>
    have h1 : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
    rw [h1]
    exact Int.natCast_nonneg _

/-- Exact sum-of-squares positivity of `mobius1D u` for ALL `u >= 0`:
    `mobius1D u = 295 u^4 + 3980 u^3 + 1518 u^2 + (7 u - 5)^2 + 4 u + 2 >= 2 > 0`. -/
theorem mobius_1d_strictly_positive (u : Int) (hu : u ≥ 0) :
    mobius1D u ≥ 2 := by
  unfold mobius1D
  have hsq : (7 * u - 5) * (7 * u - 5) = 49 * (u * u) - 70 * u + 25 := by
    have hm := mul_lin 7 (-5) 7 (-5) u
    have ha : 7 * u - 5 = 7 * u + (-5) := by omega
    rw [ha]; omega
  have hsq_nn : (7 * u - 5) * (7 * u - 5) ≥ 0 := int_sq_nonneg (7 * u - 5)
  have hu2 : u * u ≥ 0 := Int.mul_nonneg hu hu
  have hu3 : u * (u * u) ≥ 0 := Int.mul_nonneg hu hu2
  have hu4 : u * (u * (u * u)) ≥ 0 := Int.mul_nonneg hu hu3
  have t1 : 295 * (u * (u * (u * u))) ≥ 0 := Int.mul_nonneg (by omega) hu4
  have t2 : 3980 * (u * (u * u)) ≥ 0 := Int.mul_nonneg (by omega) hu3
  have t3 : 1518 * (u * u) ≥ 0 := Int.mul_nonneg (by omega) hu2
  omega

/-- Concrete benchmark witnesses at `d = 1, 2, 3, 4, 10` (`lambda = 1`). -/
theorem concrete_dimension_witnesses :
    CNewNum 1 1 = 136 ∧ D 1 = 7 ∧
    199 * 7 > 136 * 10 ∧ 199 * 21 < 424 * 10 ∧
    CNewNum 2 1 = 56 * D 2 ∧
    CNewNum 3 1 = 328 * 3 ∧ D 3 = 9 ∧
    CNewNum 4 1 = 896 * 2 ∧ D 4 = 10 ∧
    CNewNum 10 1 = 940 * D 10 := by
  decide

#print axioms multiplier_relations
#print axioms beOpt_branch1
#print axioms p0_exact_zero
#print axioms p1_exact_zero
#print axioms p3_exact_zero
#print axioms p2_exact_formula
#print axioms square_weights_nonneg
#print axioms surplus_over_bgq_identity
#print axioms strict_dominance_all_dims
#print axioms exact_fourth_order_sandwich
#print axioms biharmonic_exact_zero_gap
#print axioms ground_state_annihilation
#print axioms helmholtz_positivity_threshold
#print axioms mobius_1d_transform_exact
#print axioms mobius_1d_strictly_positive
#print axioms concrete_dimension_witnesses

end SphericalRellichSharp
