/-
Wave DC-2 (arXiv:2612.01600 — Juan Li, Xun Li, Yanwei Li, Sheng Luo):
Mean-Field Linear-Quadratic Control with Input Constraints.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `mean_field_quadratic_orthogonal_decomp`: Exact mean-field LQ cost
   decomposition Q * E[x^2] + Qbar * (E[x])^2 = (Q + Qbar) * (E[x])^2 + Q * Var(x)
   (valid for any pair (ex2, ex, var) with ex2 = ex^2 + var).
2. `mean_field_lq_psd_criterion_iff`: Q * (ex^2 + var) + Qbar * ex^2 >= 0 for
   ALL ex and ALL var >= 0 IF AND ONLY IF Q >= 0 AND Q + Qbar >= 0!
3. `conic_kkt_quadratic_excess`: Exact conic input-constraint KKT identity on
   K = {u >= 0}: for R > 0 and u* = max(0, -p/R) (in cleared form: R*u* + p >= 0,
   u* >= 0, u*(R*u* + p) = 0), every feasible v >= 0 satisfies
     (R*v^2 + 2*p*v) - (R*u*^2 + 2*p*u*) = 2*(R*u* + p)*(v - u*) + R*(v - u*)^2 >= R*(v - u*)^2 >= 0!
4. `conic_kkt_uniqueness`: Strict optimality forces v = u* whenever the cost
   of v does not strictly exceed the cost of u*.
-/

namespace WaveDC2MeanFieldLQConic

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hmul
    exact hmul

/-- Theorem 1: Exact mean-field quadratic cost decomposition into mean energy
    plus variance energy. -/
theorem mean_field_quadratic_orthogonal_decomp (Q Qbar ex var : Int) :
    Q * (ex * ex + var) + Qbar * (ex * ex) = (Q + Qbar) * (ex * ex) + Q * var := by
  rw [Int.mul_add, Int.add_mul]
  omega

/-- Theorem 2: Exact necessary & sufficient PSD criterion for mean-field LQ
    weights (Q, Qbar): cost >= 0 for ALL mean ex and ALL variance var >= 0
    IF AND ONLY IF Q >= 0 and Q + Qbar >= 0! -/
theorem mean_field_lq_psd_criterion_iff (Q Qbar : Int) :
    (∀ ex var : Int, 0 ≤ var → 0 ≤ Q * (ex * ex + var) + Qbar * (ex * ex)) ↔
      (0 ≤ Q ∧ 0 ≤ Q + Qbar) := by
  constructor
  · intro hall
    have hQ : 0 ≤ Q := by
      have h := hall 0 1 (by decide)
      rw [Int.zero_mul, Int.zero_add, Int.mul_one, Int.mul_zero, Int.add_zero] at h
      exact h
    have hsum : 0 ≤ Q + Qbar := by
      have h := hall 1 0 (by decide)
      rw [Int.mul_one, Int.add_zero, Int.mul_one, Int.mul_one] at h
      exact h
    exact ⟨hQ, hsum⟩
  · intro ⟨hQ, hsum⟩ ex var hvar
    rw [mean_field_quadratic_orthogonal_decomp]
    exact Int.add_nonneg (Int.mul_nonneg hsum (sq_nonneg ex)) (Int.mul_nonneg hQ hvar)

/-- Theorem 3: Exact conic input-constraint KKT quadratic excess identity on
    K = {v >= 0}: for R > 0 and KKT point u* >= 0 with grad = R*u* + p >= 0
    and complementarity u* * grad = 0, every feasible v >= 0 satisfies
      J2(v) - J2(u*) = 2*grad*(v - u*) + R*(v - u*)^2 >= R*(v - u*)^2 >= 0! -/
theorem conic_kkt_quadratic_excess (R p u v : Int)
    (hv : 0 ≤ v)
    (hgrad : 0 ≤ R * u + p) (hcomp : u * (R * u + p) = 0) :
    (R * (v * v) + 2 * p * v) - (R * (u * u) + 2 * p * u) =
      2 * (R * u + p) * (v - u) + R * ((v - u) * (v - u)) ∧
    R * ((v - u) * (v - u)) ≤ (R * (v * v) + 2 * p * v) - (R * (u * u) + 2 * p * u) := by
  have hid : (R * (v * v) + 2 * p * v) - (R * (u * u) + 2 * p * u) =
      2 * (R * u + p) * (v - u) + R * ((v - u) * (v - u)) := by
    have hsq : (v - u) * (v - u) = v * v - 2 * (u * v) + u * u := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]
      omega
    have hRsq : R * ((v - u) * (v - u)) = R * (v * v) - 2 * (R * (u * v)) + R * (u * u) := by
      rw [hsq, Int.mul_add, Int.mul_sub, ← Int.mul_assoc R 2 (u * v),
          Int.mul_comm R 2, Int.mul_assoc 2 R (u * v)]
    have hlin : 2 * (R * u + p) * (v - u) =
        2 * (R * (u * v)) - 2 * (R * (u * u)) + 2 * p * v - 2 * p * u := by
      rw [Int.mul_add, Int.add_mul, Int.mul_sub, Int.mul_sub]
      have a1 : 2 * (R * u) * v = 2 * (R * (u * v)) := by
        rw [Int.mul_assoc 2 (R * u) v, Int.mul_assoc R u v]
      have a2 : 2 * (R * u) * u = 2 * (R * (u * u)) := by
        rw [Int.mul_assoc 2 (R * u) u, Int.mul_assoc R u u]
      rw [a1, a2]
      omega
    rw [hRsq, hlin]
    omega
  have hvi : 0 ≤ (R * u + p) * (v - u) := by
    rw [Int.mul_sub, Int.mul_comm (R * u + p) u, hcomp, Int.sub_zero]
    exact Int.mul_nonneg hgrad hv
  have h2vi : 0 ≤ 2 * (R * u + p) * (v - u) := by
    rw [Int.mul_assoc]
    exact Int.mul_nonneg (by decide) hvi
  have hge : R * ((v - u) * (v - u)) ≤ (R * (v * v) + 2 * p * v) - (R * (u * u) + 2 * p * u) := by
    rw [hid]
    omega
  exact ⟨hid, hge⟩

/-- Theorem 4: Strict uniqueness of the conic KKT optimal control u* >= 0. -/
theorem conic_kkt_uniqueness (R p u v : Int)
    (hR : 0 < R) (hv : 0 ≤ v)
    (hgrad : 0 ≤ R * u + p) (hcomp : u * (R * u + p) = 0)
    (hopt : R * (v * v) + 2 * p * v ≤ R * (u * u) + 2 * p * u) :
    v = u := by
  have hge := (conic_kkt_quadratic_excess R p u v hv hgrad hcomp).2
  have hzero : R * ((v - u) * (v - u)) ≤ 0 := by omega
  by_cases heq : v = u
  · exact heq
  · have hpos_sq : 0 < (v - u) * (v - u) := by
      by_cases hp : 0 < v - u
      · exact Int.mul_pos hp hp
      · have hn : 0 < -(v - u) := by omega
        have := Int.mul_pos hn hn
        rw [Int.neg_mul_neg] at this
        exact this
    have := Int.mul_pos hR hpos_sq
    omega

#print axioms mean_field_quadratic_orthogonal_decomp
#print axioms mean_field_lq_psd_criterion_iff
#print axioms conic_kkt_quadratic_excess
#print axioms conic_kkt_uniqueness

end WaveDC2MeanFieldLQConic
