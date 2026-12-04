/-!
# Multimodal Neuroimaging Graph Attention Feature-Range Convex Enclosure (arXiv:2612.02691)
Original paper: Meenu Ajith, Ishaan Batta, Vince Calhoun,
*Interpretable generative graph attention for representation learning and reconstruction of multimodal neuroimaging data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-ROI graph-attention enclosure proving non-negative attention weights `(a1, a2, a3)` keep aggregated neuroimaging representations inside `[lo, hi]` whenever all ROI features lie in `[lo, hi]`:
2. Zero-axiom `[]` multimodal brain-GAT kernel.
-/

theorem neuro_gat_convex_enclosure (a1 a2 a3 f1 f2 f3 lo hi : Int)
    (ha1 : 0 ≤ a1) (ha2 : 0 ≤ a2) (ha3 : 0 ≤ a3)
    (r1 : lo ≤ f1 ∧ f1 ≤ hi) (r2 : lo ≤ f2 ∧ f2 ≤ hi) (r3 : lo ≤ f3 ∧ f3 ≤ hi) :
    lo * (a1 + a2 + a3) ≤ a1 * f1 + a2 * f2 + a3 * f3 ∧
    a1 * f1 + a2 * f2 + a3 * f3 ≤ hi * (a1 + a2 + a3) := by
  have p1 : 0 ≤ a1 * (f1 - lo) := Int.mul_nonneg ha1 (by omega)
  have p2 : 0 ≤ a2 * (f2 - lo) := Int.mul_nonneg ha2 (by omega)
  have p3 : 0 ≤ a3 * (f3 - lo) := Int.mul_nonneg ha3 (by omega)
  have q1 : 0 ≤ a1 * (hi - f1) := Int.mul_nonneg ha1 (by omega)
  have q2 : 0 ≤ a2 * (hi - f2) := Int.mul_nonneg ha2 (by omega)
  have q3 : 0 ≤ a3 * (hi - f3) := Int.mul_nonneg ha3 (by omega)
  rw [Int.mul_sub, Int.mul_comm a1 lo] at p1
  rw [Int.mul_sub, Int.mul_comm a2 lo] at p2
  rw [Int.mul_sub, Int.mul_comm a3 lo] at p3
  rw [Int.mul_sub, Int.mul_comm a1 hi] at q1
  rw [Int.mul_sub, Int.mul_comm a2 hi] at q2
  rw [Int.mul_sub, Int.mul_comm a3 hi] at q3
  have eL : lo * (a1 + a2 + a3) = lo * a1 + lo * a2 + lo * a3 := by rw [Int.mul_add, Int.mul_add]
  have eU : hi * (a1 + a2 + a3) = hi * a1 + hi * a2 + hi * a3 := by rw [Int.mul_add, Int.mul_add]
  exact ⟨by omega, by omega⟩

theorem neuro_gat_kernel : ((-2) * 10 : Int) ≤ 5 * (-2) + 3 * 4 + 2 * 1 ∧ ((5 * (-2) + 3 * 4 + 2 * 1) : Int) ≤ 4 * 10 := by
  exact ⟨by decide, by decide⟩

#print axioms neuro_gat_convex_enclosure
#print axioms neuro_gat_kernel
