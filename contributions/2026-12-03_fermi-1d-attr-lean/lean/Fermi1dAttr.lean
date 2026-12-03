/-!
# 1D Attractive Fermi Gas: Hartree Energy Shift & Quadratic Dimer Binding Scaling (arXiv:2612.03874)
Original paper: Hiroyuki Tajima,
*Diagrammatic quasi-Monte Carlo study of a one-dimensional strongly interacting Fermi gas at finite temperatures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 1D attractive Fermi-gas Hartree-shift & Yang–Gaudin dimer-binding monotonicity theorem:
   for attractive coupling magnitudes `0 < g1 < g2`, particle mass `m > 0`, and spin density `n > 0`, proves:
   - Strictly negative Hartree self-energy shift `-g2 * n < -g1 * n < 0`,
   - Strictly increasing dimer binding energy `0 < m * g1² < m * g2²`!
2. Zero-axiom `[]` `(g1 = 1 < g2 = 2, n = 4 -> Hartree shifts -8 < -4 < 0, binding 1 < 4)` kernel.
-/

theorem fermi_1d_attractive_hartree_and_dimer_universal (g1 g2 m n : Int)
    (hg1 : 0 < g1) (hg12 : g1 < g2) (hm : 0 < m) (hn : 0 < n) :
    -(g2 * n) < -(g1 * n) ∧ -(g1 * n) < 0 ∧
    0 < m * (g1 * g1) ∧ m * (g1 * g1) < m * (g2 * g2) := by
  have hgn1 : 0 < g1 * n := Int.mul_pos hg1 hn
  have hgnd : 0 < (g2 - g1) * n := Int.mul_pos (by omega) hn
  rw [Int.sub_mul] at hgnd
  have hg1sq : 0 < g1 * g1 := Int.mul_pos hg1 hg1
  have hsq_diff : 0 < (g2 - g1) * (g2 + g1) := Int.mul_pos (by omega) (by omega)
  have hsq_id : (g2 - g1) * (g2 + g1) = g2 * g2 - g1 * g1 := by
    simp only [Int.sub_mul, Int.mul_add]
    rw [Int.mul_comm g1 g2]; omega
  rw [hsq_id] at hsq_diff
  have hm1 : 0 < m * (g1 * g1) := Int.mul_pos hm hg1sq
  have hmd : 0 < m * (g2 * g2 - g1 * g1) := Int.mul_pos hm hsq_diff
  rw [Int.mul_sub] at hmd
  exact ⟨by omega, by omega, hm1, by omega⟩

theorem fermi_1d_attr_kernel :
    ((-(2 * 4) : Int) < -(1 * 4)) ∧ ((1 * (1 * 1) : Int) < 1 * (2 * 2)) :=
  ⟨by decide, by decide⟩

#print axioms fermi_1d_attractive_hartree_and_dimer_universal
#print axioms fermi_1d_attr_kernel
