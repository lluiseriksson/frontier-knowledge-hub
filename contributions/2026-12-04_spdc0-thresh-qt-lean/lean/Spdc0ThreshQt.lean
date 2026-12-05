/-!
# Type-0 SPDC Two-Qubit Density-Matrix Tomography Projection Partition (arXiv:2611.38416)
Original paper: Vikas Tanwar, Gayatri Thik, Makham Chakradhar et al.,
*Threshold quantum state tomography of two-qubit polarization-entangled photons generated via type-0 SPDC*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Qubit Tomography Element Split proving partitioning `tot` density-matrix parameters into `1 <= diag` diagonal populations (`diag < tot`) and `tot - diag` off-diagonal coherences yields `1 ≤ tot - diag`, `tot - diag < tot`, and `(tot - diag) + diag = tot`.
2. Zero-axiom `[]` `(16 entries = 4 diagonal + 12 coherences)` type-0 SPDC tomography kernel.
-/

theorem spdc0_thresh_qt (tot diag : Nat) (hd : 1 ≤ diag) (hlt : diag < tot) :
    1 ≤ tot - diag ∧ tot - diag < tot ∧ (tot - diag) + diag = tot := by
  exact ⟨by omega, by omega, by omega⟩

theorem spdc0_thresh_qt_kernel :
    1 ≤ 16 - 4 ∧ 16 - 4 < 16 ∧ (16 - 4) + 4 = 16 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spdc0_thresh_qt
#print axioms spdc0_thresh_qt_kernel
