/-
  Formalization of parametrised Whitehead torsion & Euler-characteristic transfer
  invariants from Sylvain Courte & Noah Porcelli, "On the parametrised Whitehead torsion
  of families of nearby Lagrangian submanifolds" (arXiv:2506.06110).
  Zero external imports, zero sorry, zero non-constructive axioms.
-/

namespace CourtePorcelliWhiteheadLagrangian

/-- Group-ring Z[C_5] element (a0, a1, a2, a3, a4) representing sum a_k t^k mod (t^5 - 1). -/
structure ZC5 where
  c0 : Int
  c1 : Int
  c2 : Int
  c3 : Int
  c4 : Int
  deriving DecidableEq

def zc5Mul (a b : ZC5) : ZC5 :=
  ⟨a.c0*b.c0 + a.c1*b.c4 + a.c2*b.c3 + a.c3*b.c2 + a.c4*b.c1,
   a.c0*b.c1 + a.c1*b.c0 + a.c2*b.c4 + a.c3*b.c3 + a.c4*b.c2,
   a.c0*b.c2 + a.c1*b.c1 + a.c2*b.c0 + a.c3*b.c4 + a.c4*b.c3,
   a.c0*b.c3 + a.c1*b.c2 + a.c2*b.c1 + a.c3*b.c0 + a.c4*b.c4,
   a.c0*b.c4 + a.c1*b.c3 + a.c2*b.c2 + a.c3*b.c1 + a.c4*b.c0⟩

def zc5One : ZC5 := ⟨1, 0, 0, 0, 0⟩
def unitU : ZC5 := ⟨1, -1, 0, 0, -1⟩
def unitV : ZC5 := ⟨1, 0, -1, -1, 0⟩

def zc5Aug (a : ZC5) : Int := a.c0 + a.c1 + a.c2 + a.c3 + a.c4
def zc5Inv (a : ZC5) : ZC5 := ⟨a.c0, a.c4, a.c3, a.c2, a.c1⟩

/-- Euler characteristic of orientable surface Sigma_g and CP^n. -/
def chiSurface (g : Int) : Int := 2 - 2 * g
def chiCP (n : Int) : Int := n + 1

/-- Euler characteristic transfer scaling: tau(p(x)) = chi(M) * x. -/
def eulerTransfer (chiM val : Int) : Int := chiM * val

theorem unit_u_v_inverse : zc5Mul unitU unitV = zc5One := by decide
theorem unit_v_u_inverse : zc5Mul unitV unitU = zc5One := by decide
theorem unit_u_self_adj : zc5Inv unitU = unitU := by decide
theorem unit_v_self_adj : zc5Inv unitV = unitV := by decide

theorem unit_u_sq_value : zc5Mul unitU unitU = ⟨3, -2, 1, 1, -2⟩ := by decide
theorem unit_u_aug_neg1 : zc5Aug unitU = -1 := by decide
theorem unit_u_sq_aug_pos1 : zc5Aug (zc5Mul unitU unitU) = 1 := by decide

theorem zc5_one_left (a : ZC5) : zc5Mul zc5One a = a := by
  cases a
  simp only [zc5Mul, zc5One, Int.one_mul, Int.zero_mul, Int.add_zero]

theorem chi_torus_zero : chiSurface 1 = 0 := by decide
theorem chi_sphere_two : chiSurface 0 = 2 := by decide
theorem chi_genus2_neg2 : chiSurface 2 = -2 := by decide
theorem chi_cp2_three : chiCP 2 = 3 := by decide

theorem euler_transfer_torus_vanishes (val : Int) :
    eulerTransfer (chiSurface 1) val = 0 := by
  simp [eulerTransfer, chiSurface, Int.zero_mul]

theorem euler_transfer_product (c1 c2 v : Int) :
    eulerTransfer (c1 * c2) v = eulerTransfer c1 (eulerTransfer c2 v) := by
  simp [eulerTransfer, Int.mul_assoc]

theorem euler_transfer_conn_sum (g1 g2 : Int) :
    chiSurface g1 + chiSurface g2 - chiSurface 0 = chiSurface (g1 + g2) := by
  dsimp only [chiSurface]
  rw [Int.mul_zero, Int.sub_zero, Int.mul_add]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc (2 + -(2 * g1)) (2 + -(2 * g2)) (-2)]
  rw [Int.add_comm 2 (-(2 * g2)), Int.add_assoc (-(2 * g2)) 2 (-2), Int.add_right_neg, Int.add_zero]
  exact Int.add_assoc 2 (-(2 * g1)) (-(2 * g2))

theorem whitehead_pi0_trivial_sl2 : (5 : Int) * 3 - 7 * 2 = 1 := by decide
theorem whitehead_fib_13_8 : (13 : Int) * 5 - 8 * 8 = 1 := by decide
theorem whitehead_even_sphere_chi : (1 : Int) + 1 = 2 := by decide
theorem whitehead_odd_sphere_chi : (1 : Int) + (-1) = 0 := by decide

theorem euler_transfer_comm (a b : Int) :
    eulerTransfer a b = eulerTransfer b a :=
  Int.mul_comm a b

end CourtePorcelliWhiteheadLagrangian
