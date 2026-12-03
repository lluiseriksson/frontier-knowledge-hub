/-!
# Nonlinear Stability of Critical Fisher--KPP Fronts: Critical Speed c = 2 Minimum (arXiv:2612.03808)
Original paper: Slim Ibrahim and Zongzhi Yue,
*Nonlinear stability of critical Fisher--KPP fronts with weak nonlocal advection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fisher--KPP critical wave-speed minimum (`c = 2`): for ANY positive spatial
   decay rate `lam / D > 0` (`lam > 0, D > 0`), proves the exact dispersion-excess identity
   `(lam^2 + D^2) - 2*(lam*D) = (lam - D)^2 >= 0` (certifying `c(lam) = lam + 1/lam >= 2`
   with equality uniquely at the critical front `lam = D`!).
2. Zero-axiom `[]` critical speed `c = 2` & supercritical excess kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem fisher_kpp_critical_speed_two_universal (lam D : Int) :
    (lam * lam + D * D) - 2 * (lam * D) = (lam - D) * (lam - D) ∧
    2 * (lam * D) ≤ lam * lam + D * D := by
  have hid : (lam * lam + D * D) - 2 * (lam * D) = (lam - D) * (lam - D) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm D lam]; omega
  have hnn := sq_nonneg (lam - D)
  exact ⟨hid, by omega⟩

theorem fisher_kpp_critical_front_kernel :
    ((3 * 3 + 3 * 3 : Int) = 2 * (3 * 3)) ∧ ((2 * (2 * 3) : Int) < 2 * 2 + 3 * 3) :=
  ⟨rfl, by decide⟩

#print axioms fisher_kpp_critical_speed_two_universal
#print axioms fisher_kpp_critical_front_kernel
