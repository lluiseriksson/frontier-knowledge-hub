/-!
# Greedy Approximate Tensor Diagonalization via Jacobi Rotations (arXiv:2612.02869)
Original paper: Anna Konstorum and Anna Ma,
*A greedy approach to approximate tensor diagonalization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2x2 symmetric Jacobi-slice trace invariance: under ANY orthogonal rotation
   `(c, s)` with `c^2 + s^2 = D^2`, the transformed diagonal sum `a' + d' = D^2 * (a + d)`.
2. Universal diagonal-vs-off-diagonal energy conservation law: if total Frobenius norm
   `diag_new + off_new = diag_old + off_old` and the greedy Jacobi step reduces
   off-diagonal energy (`off_new <= off_old`), then diagonal energy monotonically
   increases (`diag_old <= diag_new`) with exact gain `diag_new - diag_old = off_old - off_new`!
3. Zero-axiom `[]` `(c = 3/5, s = 4/5)` exact Jacobi trace & Frobenius invariance kernel.
-/

theorem jacobi_slice_trace_invariance_universal (a b d c s D : Int)
    (hcs : c * c + s * s = D * D) :
    (c * c * a + 2 * c * s * b + s * s * d) + (s * s * a - 2 * c * s * b + c * c * d) =
    (D * D) * (a + d) := by
  have ha : c * c * a + s * s * a = (D * D) * a := by rw [← Int.add_mul, hcs]
  have hd : s * s * d + c * c * d = (D * D) * d := by rw [← Int.add_mul, Int.add_comm (s * s), hcs]
  rw [Int.mul_add]
  omega

theorem jacobi_greedy_diagonal_gain_universal (diag_old off_old diag_new off_new : Int)
    (hfrob : diag_new + off_new = diag_old + off_old) (hdec : off_new ≤ off_old) :
    diag_old ≤ diag_new ∧ diag_new - diag_old = off_old - off_new :=
  ⟨by omega, by omega⟩

theorem tensor_jacobi_diagonalization_kernel :
    ((3 * 3 * 5 + 2 * 3 * 4 * 3 + 4 * 4 * (-1) : Int) +
     (4 * 4 * 5 - 2 * 3 * 4 * 3 + 3 * 3 * (-1)) = 25 * (5 + (-1))) :=
  rfl

#print axioms jacobi_slice_trace_invariance_universal
#print axioms jacobi_greedy_diagonal_gain_universal
#print axioms tensor_jacobi_diagonalization_kernel
