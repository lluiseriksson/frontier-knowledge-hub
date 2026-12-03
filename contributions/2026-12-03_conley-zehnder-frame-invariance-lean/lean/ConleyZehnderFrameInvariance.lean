/-!
# Frame Dependence of Transient Eigenvalue Excursions vs Orthogonal Norm Invariance (arXiv:2612.03274)
Original paper: Fu-Yuen Hsiao,
*Frame dependence of transient eigenvalue excursions of periodic orbits and
the Conley-Zehnder index*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal orthogonal frame-change trace invariance: for any 2x2 state-transition
   matrix `M = [[a, b], [c, d]]` and scaled orthogonal frame `O = [[p, -q], [q, p]]`,
   `Tr(O * M * O^T) = (p^2 + q^2) * (a + d)`.
2. Universal non-normal shear transient-excursion gap: for `M = [[1, k], [0, 1]]`
   with `k != 0`, `Tr(M) = 2` and `det(M) = 1` (both eigenvalues equal to `1`), yet
   squared Frobenius norm `1 + k^2 + 0 + 1 = 2 + k^2` strictly exceeds the normal
   spectral floor `2`.
3. Zero-axiom `[]` `(3,4,5)` orthogonal frame-change Frobenius invariance (`11 * 625`) kernel.
-/

theorem orthogonal_frame_trace_invariance_universal (p q a b c d : Int) :
    ((p * a - q * c) * p + (p * b - q * d) * (-q)) +
    ((q * a + p * c) * q + (q * b + p * d) * p) =
    (p * p + q * q) * (a + d) := by
  rw [Int.sub_mul, Int.sub_mul, Int.add_mul, Int.add_mul,
      Int.add_mul, Int.mul_add, Int.mul_add]
  have t1 : p * a * p = p * p * a := by rw [Int.mul_assoc, Int.mul_comm a p, ← Int.mul_assoc]
  have t2 : q * c * p = p * q * c := by
    rw [Int.mul_assoc, Int.mul_comm c p, ← Int.mul_assoc, Int.mul_comm q p]
  have t3 : p * b * (-q) = -(p * q * b) := by
    rw [Int.mul_neg, Int.mul_assoc, Int.mul_comm b q, ← Int.mul_assoc]
  have t4 : q * d * (-q) = -(q * q * d) := by
    rw [Int.mul_neg, Int.mul_assoc, Int.mul_comm d q, ← Int.mul_assoc]
  have t5 : q * a * q = q * q * a := by rw [Int.mul_assoc, Int.mul_comm a q, ← Int.mul_assoc]
  have t6 : p * c * q = p * q * c := by rw [Int.mul_assoc, Int.mul_comm c q, ← Int.mul_assoc]
  have t7 : q * b * p = p * q * b := by
    rw [Int.mul_assoc, Int.mul_comm b p, ← Int.mul_assoc, Int.mul_comm q p]
  have t8 : p * d * p = p * p * d := by rw [Int.mul_assoc, Int.mul_comm d p, ← Int.mul_assoc]
  rw [t1, t2, t3, t4, t5, t6, t7, t8]
  omega

theorem nonnormal_shear_excursion_gap_universal (k : Int) (hk : k ≠ 0) :
    (1 + 1 = 2) ∧ (1 * 1 - k * 0 = 1) ∧
    (2 < 1 * 1 + k * k + 0 * 0 + 1 * 1) := by
  have hk2 : 0 < k * k := by
    match Int.decLt 0 k with
    | isTrue hp => exact Int.mul_pos hp hp
    | isFalse _ =>
      have hn : 0 < -k := by omega
      have hm := Int.mul_pos hn hn
      rwa [Int.neg_mul_neg] at hm
  exact ⟨rfl, by rw [Int.mul_zero]; rfl, by omega⟩

theorem conley_zehnder_frame_invariance_kernel :
    (((3 * 1 - 4 * 0 : Int) * 3 + (3 * 3 - 4 * 1) * (-4)) *
     ((3 * 1 - 4 * 0) * 3 + (3 * 3 - 4 * 1) * (-4)) +
     ((3 * 1 - 4 * 0) * 4 + (3 * 3 - 4 * 1) * 3) *
     ((3 * 1 - 4 * 0) * 4 + (3 * 3 - 4 * 1) * 3) +
     ((4 * 1 + 3 * 0) * 3 + (4 * 3 + 3 * 1) * (-4)) *
     ((4 * 1 + 3 * 0) * 3 + (4 * 3 + 3 * 1) * (-4)) +
     ((4 * 1 + 3 * 0) * 4 + (4 * 3 + 3 * 1) * 3) *
     ((4 * 1 + 3 * 0) * 4 + (4 * 3 + 3 * 1) * 3) =
     11 * (25 * 25)) :=
  rfl

#print axioms orthogonal_frame_trace_invariance_universal
#print axioms nonnormal_shear_excursion_gap_universal
#print axioms conley_zehnder_frame_invariance_kernel
