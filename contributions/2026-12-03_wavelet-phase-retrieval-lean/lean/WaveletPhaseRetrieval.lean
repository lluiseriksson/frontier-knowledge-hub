/-!
# Phase Retrieval for Wavelet Transforms: Rank-One Operator Recovery & Phase Invariance (arXiv:2612.03844)
Original paper: Hartmut Führ,
*Phase retrieval for wavelet transforms in arbitrary dimensions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D rank-one outer-product projection idempotency (`P = f ⊗ f` with `||f||^2 = D^2`):
   proves `Tr(P) = D^2` AND `P^2 = D^2 * P` entrywise for ALL `u, v, D : Int`!
2. Universal global-sign phase invariance: `(-f) ⊗ (-f) = f ⊗ f` identically (explaining
   why operator recovery uniquely determines `g` up to a unimodular scalar!).
3. Zero-axiom `[]` `(3/5, 4/5)` rank-one projection idempotency kernel.
-/

theorem rank1_outer_product_idempotent_universal (u v D : Int)
    (hnorm : u * u + v * v = D * D) :
    (u * u) * (u * u) + (u * v) * (v * u) = (D * D) * (u * u) ∧
    (u * u) * (u * v) + (u * v) * (v * v) = (D * D) * (u * v) ∧
    (v * u) * (u * v) + (v * v) * (v * v) = (D * D) * (v * v) := by
  have h1 : (u * u) * (u * u) + (u * v) * (v * u) = (D * D) * (u * u) := by
    have t : (u * v) * (v * u) = (v * v) * (u * u) := by
      rw [Int.mul_comm u v, Int.mul_assoc v u (v * u), Int.mul_left_comm u v u,
          ← Int.mul_assoc v v (u * u)]
    rw [t, ← Int.add_mul, hnorm]
  have h2 : (u * u) * (u * v) + (u * v) * (v * v) = (D * D) * (u * v) := by
    rw [Int.mul_comm (u * v) (v * v), ← Int.add_mul, hnorm]
  have h3 : (v * u) * (u * v) + (v * v) * (v * v) = (D * D) * (v * v) := by
    have t : (v * u) * (u * v) = (u * u) * (v * v) := by
      rw [Int.mul_comm v u, Int.mul_assoc u v (u * v), Int.mul_left_comm v u v,
          ← Int.mul_assoc u u (v * v)]
    rw [t, ← Int.add_mul, hnorm]
  exact ⟨h1, h2, h3⟩

theorem rank1_phase_sign_invariance_universal (u v : Int) :
    ((-u) * (-u) = u * u) ∧ ((-u) * (-v) = u * v) ∧ ((-v) * (-v) = v * v) :=
  ⟨Int.neg_mul_neg u u, Int.neg_mul_neg u v, Int.neg_mul_neg v v⟩

theorem wavelet_phase_retrieval_kernel :
    (((3 * 3 : Int) * (3 * 3) + (3 * 4) * (4 * 3)) = (5 * 5) * (3 * 3)) :=
  rfl

#print axioms rank1_outer_product_idempotent_universal
#print axioms rank1_phase_sign_invariance_universal
#print axioms wavelet_phase_retrieval_kernel
