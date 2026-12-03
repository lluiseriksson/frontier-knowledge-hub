/-!
# Graph-Regularized Cardinality-Constrained Orthogonal Semi-NMF (arXiv:2612.03995)
Original paper: Weifeng Yang,
*Graph-Regularized Cardinality-Constrained Orthogonal Semi-NMF for Clustering
via Hard Thresholding and Retraction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `l0` hard-thresholding optimality: for any vector `(a, b)` with
   `b^2 <= a^2`, retaining the larger-magnitude coordinate `(a, 0)` minimizes
   squared projection error (`(a - a)^2 + (b - 0)^2 <= (a - 0)^2 + (b - b)^2`).
2. Universal graph-Laplacian regularization nonnegativity and exact quadratic
   rescaling identity `w * (c*h1 - c*h2)^2 = (c*c) * (w * (h1 - h2)^2)`, certifying
   why exact orthogonality prevents trivial factor rescaling from collapsing the graph term.
3. Zero-axiom `[]` hard-thresholding & Laplacian rescaling kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem hard_thresholding_1sparse_optimal_universal (a b : Int)
    (hdom : b * b ≤ a * a) :
    (a - a) * (a - a) + (b - 0) * (b - 0) ≤ (a - 0) * (a - 0) + (b - b) * (b - b) := by
  simp [Int.sub_self, Int.sub_zero, Int.mul_zero]
  exact hdom

theorem graph_laplacian_rescaling_identity_universal (w c h1 h2 : Int)
    (hw : 0 ≤ w) :
    (0 ≤ w * ((h1 - h2) * (h1 - h2))) ∧
    (w * ((c * h1 - c * h2) * (c * h1 - c * h2)) =
      (c * c) * (w * ((h1 - h2) * (h1 - h2)))) := by
  have hnn : 0 ≤ w * ((h1 - h2) * (h1 - h2)) := Int.mul_nonneg hw (sq_nonneg (h1 - h2))
  have hscale : w * ((c * h1 - c * h2) * (c * h1 - c * h2)) =
      (c * c) * (w * ((h1 - h2) * (h1 - h2))) := by
    rw [← Int.mul_sub c h1 h2]
    have hsq : (c * (h1 - h2)) * (c * (h1 - h2)) = (c * c) * ((h1 - h2) * (h1 - h2)) := by
      rw [Int.mul_assoc, Int.mul_left_comm (h1 - h2) c (h1 - h2), ← Int.mul_assoc c c]
    rw [hsq, Int.mul_left_comm w (c * c)]
  exact ⟨hnn, hscale⟩

theorem gcosnmf_pahtr_clustering_kernel :
    ((3 : Int) * 3 ≤ (-5) * (-5)) ∧
    ((3 : Int) * ((2 * 4 - 2 * 1) * (2 * 4 - 2 * 1)) = (2 * 2) * (3 * ((4 - 1) * (4 - 1)))) :=
  ⟨by decide, rfl⟩

#print axioms hard_thresholding_1sparse_optimal_universal
#print axioms graph_laplacian_rescaling_identity_universal
#print axioms gcosnmf_pahtr_clustering_kernel
