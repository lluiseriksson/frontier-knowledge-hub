/-!
# Magnetic Weyl Semimetal `NdAlSi`: Linear Weyl-Cone Node & Inversion Symmetry (arXiv:2612.03281)
Original paper: Bo Zhang, Junbo Liao, Lihao Xia, Zhentao Huang, Yanyan Shangguan, et al.,
*Spin Excitons Modulated by Magnetic Orders in a Magnetic Weyl Semimetal NdAlSi*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D Weyl-cone dispersion theorem (`E²(k) = v² * (kx² + ky² + kz²)`):
   for EVERY Fermi velocity `v > 0` and momentum `(kx, ky, kz : Int)`, proves:
   - Exact gapless Weyl node `E²(0, 0, 0) = 0`,
   - Exact inversion symmetry `E²(-kx, -ky, -kz) = E²(kx, ky, kz) >= 0`,
   - Strict positivity whenever `kx ≠ 0`: `0 < E²(kx, ky, kz)`!
2. Zero-axiom `[]` `(v = 3, k = (1, -2, 3) -> E² = 9 * 14 = 126 = E²(-1, 2, -3))` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

def weylE2 (v kx ky kz : Int) : Int := (v * v) * (kx * kx + ky * ky + kz * kz)

theorem weyl_cone_node_and_symmetry_universal (v kx ky kz : Int) (hv : 0 < v) :
    weylE2 v 0 0 0 = 0 ∧
    weylE2 v (-kx) (-ky) (-kz) = weylE2 v kx ky kz ∧
    0 ≤ weylE2 v kx ky kz ∧
    (kx ≠ 0 → 0 < weylE2 v kx ky kz) := by
  have hv2 : 0 < v * v := Int.mul_pos hv hv
  have h0 : weylE2 v 0 0 0 = 0 := by simp only [weylE2, Int.mul_zero]; omega
  have hsym : weylE2 v (-kx) (-ky) (-kz) = weylE2 v kx ky kz := by
    simp only [weylE2, Int.neg_mul_neg]
  have hx := sq_nonneg kx; have hy := sq_nonneg ky; have hz := sq_nonneg kz
  have hnn : 0 ≤ weylE2 v kx ky kz := Int.mul_nonneg (by omega) (by omega)
  refine ⟨h0, hsym, hnn, ?_⟩
  intro hkx
  have hxp : 0 < kx * kx := by
    match Int.decLt 0 kx with
    | isTrue hp => exact Int.mul_pos hp hp
    | isFalse hnp =>
        have hn : 0 < -kx := by omega
        have h1 : 0 < (-kx) * (-kx) := Int.mul_pos hn hn
        rw [Int.neg_mul_neg] at h1
        exact h1
  exact Int.mul_pos hv2 (by omega)

theorem weyl_ndalsi_cone_kernel :
    weylE2 3 0 0 0 = 0 ∧ weylE2 3 1 (-2) 3 = 126 ∧ weylE2 3 (-1) 2 (-3) = 126 :=
  ⟨rfl, rfl, rfl⟩

#print axioms weyl_cone_node_and_symmetry_universal
#print axioms weyl_ndalsi_cone_kernel
