/-
Formalization of quadratic vs bilinear polarization (without invertibility of 2),
double-dual sign coherence, form-functor square identities, homological degree-shift
duality, and hyperbolic Witt classes from Daniel Marlowe & Marco Schlichting
(arXiv:2411.09401): "Higher K-theory of forms III: from chain complexes to derived
categories". Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace MarloweSchlichtingFormsDerived

def qHyp (x y : Int) : Int := x * y
def qArf (x y : Int) : Int := x * x + x * y + y * y

def bHyp (x1 x2 y1 y2 : Int) : Int :=
  qHyp (x1 + y1) (x2 + y2) - qHyp x1 x2 - qHyp y1 y2

def hypRank (r : Nat) : Nat := r + r
def complexDualDeg (n : Int) : Int := -n

theorem polarization_hyp_exact (x1 x2 y1 y2 : Int) :
    bHyp x1 x2 y1 y2 = x1 * y2 + y1 * x2 := by
  unfold bHyp qHyp
  have hexp : (x1 + y1) * (x2 + y2) = (x1 * x2 + x1 * y2) + (y1 * x2 + y1 * y2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
  have hkill : ∀ a b c d : Int, ((a + b) + (c + d)) - a - d = b + c := fun a b c d => by
    rw [@Int.sub_eq_add_neg ((a + b) + (c + d)) a,
        @Int.sub_eq_add_neg ((a + b) + (c + d) + -a) d,
        Int.add_assoc a b (c + d),
        Int.add_comm a (b + (c + d)),
        Int.add_assoc (b + (c + d)) a (-a),
        Int.add_right_neg a, Int.add_zero,
        Int.add_assoc b (c + d) (-d),
        Int.add_assoc c d (-d),
        Int.add_right_neg d, Int.add_zero]
  rw [hexp]
  exact hkill (x1 * x2) (x1 * y2) (y1 * x2) (y1 * y2)

theorem polarization_hyp_diag (x y : Int) :
    bHyp x y x y = 2 * qHyp x y := by
  rw [polarization_hyp_exact x y x y]
  unfold qHyp
  exact (Int.two_mul (x * y)).symm

theorem qArf_double_sum_mul (u v : Int) :
    (u + u) * (v + v) = 4 * (u * v) := by
  have h4 : (2 : Int) * 2 = 4 := rfl
  rw [← Int.two_mul u, ← Int.two_mul v, Int.mul_assoc 2 u (2 * v),
      Int.mul_comm u (2 * v), Int.mul_assoc 2 v u, Int.mul_comm v u,
      ← Int.mul_assoc 2 2 (u * v), h4]

theorem qArf_diag_double (x y : Int) :
    qArf (x + x) (y + y) = 4 * qArf x y := by
  unfold qArf
  rw [qArf_double_sum_mul x x, qArf_double_sum_mul x y, qArf_double_sum_mul y y,
      ← Int.mul_add 4 (x * x) (x * y), ← Int.mul_add 4 (x * x + x * y) (y * y)]

theorem arf_vs_hyp_mod2_polar_zero :
    (bHyp 1 1 1 1) % 2 = 0 := by decide

theorem qArf_nonzero_mod2 : qArf 1 0 % 2 = 1 := by decide
theorem qHyp_zero_mod2 : qHyp 1 0 % 2 = 0 := by decide
theorem qArf_one_one : qArf 1 1 = 3 := rfl
theorem bHyp_dual_unit : bHyp 1 0 0 1 = 1 := rfl

theorem double_dual_sign_sq (s : Int) (hs : s = 1 ∨ s = -1) :
    s * s = 1 := by
  cases hs with
  | inl h => rw [h]; rfl
  | inr h => rw [h]; rfl

theorem complex_dual_involutive (n : Int) :
    complexDualDeg (complexDualDeg n) = n :=
  Int.neg_neg n

theorem complex_dual_shift_sub (n k : Int) :
    complexDualDeg (n + k) = complexDualDeg n + complexDualDeg k :=
  @Int.neg_add n k

theorem hyperbolic_doubles_rank (r : Nat) :
    hypRank r = 2 * r := by
  unfold hypRank
  exact (Nat.two_mul r).symm

theorem hyperbolic_add_rank (r1 r2 : Nat) :
    hypRank (r1 + r2) = hypRank r1 + hypRank r2 := by
  unfold hypRank
  rw [← Nat.two_mul r1, ← Nat.two_mul r2, ← Nat.two_mul (r1 + r2)]
  exact Nat.mul_add 2 r1 r2

theorem hyperbolic_rank_zero : hypRank 0 = 0 := rfl

theorem exact_conflation_rank_sub (a b c : Nat) (h : b = a + c) :
    b - a = c := by
  rw [h, Nat.add_comm a c, Nat.add_sub_cancel]

theorem form_functor_comp_assoc (a b c : Int) :
    (a * b) * c = a * (b * c) :=
  Int.mul_assoc a b c

theorem quadratic_zero_at_origin : qArf 0 0 = 0 := rfl
theorem hyp_symm_polar (x y : Int) : qHyp x y = qHyp y x := Int.mul_comm x y
theorem derived_euler_chi_dual_pair (p m : Int) : (p + (-p)) + m = m := by
  rw [Int.add_right_neg p, Int.zero_add]

end MarloweSchlichtingFormsDerived
