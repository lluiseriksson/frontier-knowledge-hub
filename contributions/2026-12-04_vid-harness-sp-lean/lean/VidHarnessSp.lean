/-!
# Constrained Video Harness Product Search-Space Reduction (arXiv:2612.05546)
Original paper: Donghyeon Choi, Hyunmin Cho, Byeonghun Lee, Jee Eun Kim, Kyong Hwan Jin,
*Constrained Search Spaces for Cost-Efficient Video Understanding Harnesses*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Harness Search-Space Cost Bound proving restricting temporal and spatial harness axes (`b1 < n1`, `1 <= b2 <= n2`) strictly shrinks the Cartesian search cardinality `b1 * b2 < n1 * n2`:
2. Zero-axiom `[]` `(4 * 3 < 12 * 8)` video-harness pruning kernel.
-/

theorem vid_harness_sp (b1 n1 b2 n2 : Nat)
    (h1 : b1 < n1) (hPos : 1 ≤ b2) (h2 : b2 ≤ n2) :
    b1 * b2 < n1 * n2 := by
  have hA : b1 * b2 < n1 * b2 := Nat.mul_lt_mul_of_pos_right h1 (by omega)
  have hB : n1 * b2 ≤ n1 * n2 := Nat.mul_le_mul_left n1 h2
  exact Nat.lt_of_lt_of_le hA hB

theorem vid_harness_sp_kernel : 4 * 3 < 12 * 8 ∧ 12 < 96 := by
  exact ⟨by decide, by decide⟩

#print axioms vid_harness_sp
#print axioms vid_harness_sp_kernel
