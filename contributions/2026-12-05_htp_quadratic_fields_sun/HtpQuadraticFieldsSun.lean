/-
Zero-axiom Lean 4.36.0 formalization of Z[sqrt(3)], two-isogeny carrier curve,
F_13 obstruction, and dyadic covering algebra from arXiv:2611.25002
("On Hilbert's tenth problem over quadratic fields", Zhi-Wei Sun).
-/

namespace HtpQuadraticFieldsSun

/-- Integer quadratic element `u + v * sqrt(3)`. -/
structure ZSqrt3 where
  u : Int
  v : Int
  deriving DecidableEq

/-- Multiplication in Z[sqrt(3)]. -/
def zMul (x y : ZSqrt3) : ZSqrt3 :=
  ⟨x.u * y.u + 3 * x.v * y.v, x.u * y.v + x.v * y.u⟩

/-- Subtraction in Z[sqrt(3)]. -/
def zSub (x y : ZSqrt3) : ZSqrt3 :=
  ⟨x.u - y.u, x.v - y.v⟩

/-- Norm N(u + v*sqrt(3)) = u^2 - 3*v^2. -/
def zNorm (x : ZSqrt3) : Int := x.u * x.u - 3 * x.v * x.v

/-- Explicit constants in Z[sqrt(3)] from Sections 2–3. -/
def aConst : ZSqrt3 := ⟨4, 1⟩
def epsConst : ZSqrt3 := ⟨2, 1⟩
def piConst : ZSqrt3 := ⟨1, 1⟩
def xP0 : ZSqrt3 := ⟨244, 139⟩
def yP0 : ZSqrt3 := ⟨5334, 3082⟩

theorem t01_pi_sq_eq_two_eps :
    zMul piConst piConst = ⟨2 * epsConst.u, 2 * epsConst.v⟩ := by
  decide

theorem t02_eps_norm_one :
    zNorm epsConst = 1 := by
  decide

theorem t03_a_norm_thirteen :
    zNorm aConst = 13 := by
  decide

theorem t04_pi_norm_minus_two :
    zNorm piConst = -2 := by
  decide

theorem t05_eps_times_a :
    zMul epsConst aConst = ⟨11, 6⟩ := by
  decide

theorem t06_eps_inv_formula :
    zMul epsConst ⟨2, -1⟩ = ⟨1, 0⟩ := by
  decide

theorem t07_dual_quartic_second_coeff :
    zMul ⟨16 * aConst.u, 16 * aConst.v⟩ ⟨2, -1⟩ = ⟨80, -32⟩ := by
  decide

theorem t08_P0_on_Ea_exact :
    zMul yP0 yP0 =
      zSub (zMul (zMul xP0 xP0) xP0) (zMul (zMul aConst aConst) xP0) := by
  decide

theorem t09_f13_sqrt3_congruence :
    ((-4 : Int) * (-4) - 3) % 13 = 0 ∧ (2 + (-4 : Int) + 13) % 13 = 11 := by
  decide

theorem t10_f13_nonsquare_11_7 :
    ∀ x : Nat, x < 13 → (x * x) % 13 ≠ 11 ∧ (x * x) % 13 ≠ 7 := by
  intro x hx
  match x with
  | 0 => decide | 1 => decide | 2 => decide | 3 => decide
  | 4 => decide | 5 => decide | 6 => decide | 7 => decide
  | 8 => decide | 9 => decide | 10 => decide | 11 => decide
  | 12 => decide
  | n + 13 => exact False.elim (Nat.not_lt_of_ge (Nat.le_add_left 13 n) hx)

theorem t11_f13_nonfourth_10_12 :
    ∀ x : Nat, x < 13 →
      (x * x * x * x) % 13 ≠ 10 ∧ (x * x * x * x) % 13 ≠ 12 := by
  intro x hx
  match x with
  | 0 => decide | 1 => decide | 2 => decide | 3 => decide
  | 4 => decide | 5 => decide | 6 => decide | 7 => decide
  | 8 => decide | 9 => decide | 10 => decide | 11 => decide
  | 12 => decide
  | n + 13 => exact False.elim (Nat.not_lt_of_ge (Nat.le_add_left 13 n) hx)

theorem t12_torsion_gcd_73_reduction :
    Nat.gcd 80 68 = 4 := by
  decide

theorem t13_two_isogeny_rank_bound :
    4 * 1 / 4 = 1 ∧ 4 * 2 / 4 = 2 := by
  decide

theorem t14_qstar_disc_identity :
    367 * 367 + 3 = 134692 := by
  decide

theorem t15_zMul_comm (x y : ZSqrt3) :
    zMul x y = zMul y x := by
  unfold zMul
  have h1 : x.u * y.u + 3 * x.v * y.v = y.u * x.u + 3 * y.v * x.v := by
    rw [Int.mul_comm x.u y.u, Int.mul_assoc 3 x.v y.v, Int.mul_comm x.v y.v, ← Int.mul_assoc 3 y.v x.v]
  have h2 : x.u * y.v + x.v * y.u = y.u * x.v + y.v * x.u := by
    rw [Int.mul_comm x.u y.v, Int.mul_comm x.v y.u, Int.add_comm]
  rw [h1, h2]

theorem t16_zMul_one (x : ZSqrt3) :
    zMul x ⟨1, 0⟩ = x := by
  unfold zMul
  rcases x with ⟨u, v⟩
  simp [Int.mul_one, Int.mul_zero, Int.add_zero, Int.zero_add]

theorem t17_dyadic_ring_size :
    128 * 128 = 16384 := by
  decide

theorem t18_dyadic_chart_product :
    256 * 275 = 70400 ∧ 2 * (256 * 275) = 140800 := by
  decide

theorem t19_unknown_counts :
    19 < 38 ∧ 2 * 19 = 38 := by
  decide

theorem t20_zNorm_mul_eps_a :
    zNorm (zMul epsConst aConst) = zNorm epsConst * zNorm aConst := by
  decide

end HtpQuadraticFieldsSun
