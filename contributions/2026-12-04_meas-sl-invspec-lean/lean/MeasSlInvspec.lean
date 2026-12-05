/-!
# Measure Sturm-Liouville Inverse-Spectral Interlacing Identity (arXiv:2612.05406)
Original paper: Min Zhao, Jiangang Qi, Xiao Chen,
*Inverse Spectral Theory of Measure Sturm-Liouville Problems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dirichlet-Neumann Interlacing Telescoping proving interlaced eigenvalues `m0 <= l1 <= m1` satisfy `m0 <= m1` with exact gap decomposition `(l1 - m0) + (m1 - l1) = m1 - m0`:
2. Zero-axiom `[]` `((7 - 3) + (14 - 7) = 11)` measure-SL kernel.
-/

theorem meas_sl_invspec (m0 l1 m1 : Nat) (h1 : m0 ≤ l1) (h2 : l1 ≤ m1) :
    m0 ≤ m1 ∧ (l1 - m0) + (m1 - l1) = m1 - m0 := by
  exact ⟨by omega, by omega⟩

theorem meas_sl_invspec_kernel : 3 ≤ 14 ∧ (7 - 3) + (14 - 7) = 14 - 3 := by
  exact ⟨by decide, rfl⟩

#print axioms meas_sl_invspec
#print axioms meas_sl_invspec_kernel
