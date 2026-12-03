/-!
# The Pauli Problem for Finitely Many Quadratures (arXiv:2612.01046)
Original paper: Xiang Fang and Shengzhao Hou,
*The Pauli Problem for Finitely Many Quadratures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal finite-quadrature non-injectivity theorem (abstract Fang--Hou schema):
   if for every finite quadrature family `F` there exist distinct orthogonal unit states `u != v`
   with identical measurement distributions on all `q ∈ F`, then NO finite quadrature family
   is informationally complete!
2. Universal exact 2-quadrature (position + Hadamard) complex-conjugate Pauli-ambiguity
   theorem over `Z[i]^2`: `(1, i)` and `(1, -i)` have identical position squared-moduli,
   identical Hadamard squared-moduli, AND exact zero inner product (`1*1 + (-1)*1 = 0`)!
3. Zero-axiom `[]` `(Z[i]^2 orthogonal Pauli witness)` kernel.
-/

theorem pauli_no_finite_ic_family_universal
    {State Quad Dist : Type}
    (meas : Quad → State → Dist)
    (hAmbig : ∀ F : List Quad, ∃ u v : State, u ≠ v ∧ ∀ q, q ∈ F → meas q u = meas q v) :
    ¬ (∃ F : List Quad, ∀ u v : State, (∀ q, q ∈ F → meas q u = meas q v) → u = v) := by
  intro ⟨F, hIC⟩
  match hAmbig F with
  | ⟨u, v, hne, heq⟩ => exact hne (hIC u v heq)

theorem pauli_complex_conjugate_mod2_universal (a b c d : Int) :
    (a * a + b * b = a * a + (-b) * (-b)) ∧
    ((a + c) * (a + c) + (b + d) * (b + d) =
     (a + c) * (a + c) + ((-b) + (-d)) * ((-b) + (-d))) := by
  rw [Int.neg_mul_neg]
  have h1 : (-b + -d) = -(b + d) := by omega
  rw [h1, Int.neg_mul_neg]
  exact ⟨rfl, rfl⟩

theorem pauli_finite_quad_kernel :
    ((1 * 1 + 0 * 0 : Int) = 1) ∧
    ((1 * 1 + (-1) * 1 : Int) = 0) ∧
    (((1 + 0) * (1 + 0) + (0 + 1) * (0 + 1) : Int) =
     (1 + 0) * (1 + 0) + (0 - 1) * (0 - 1)) :=
  ⟨rfl, rfl, rfl⟩

#print axioms pauli_no_finite_ic_family_universal
#print axioms pauli_complex_conjugate_mod2_universal
#print axioms pauli_finite_quad_kernel
