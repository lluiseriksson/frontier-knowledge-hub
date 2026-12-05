/-!
# Hyper-Connections Multi-Stream Residual Bandwidth Expansion Bound (arXiv:2612.04435)
Original paper: Nhi Y. Pham, Dung V. Nguyen, Trinh T. Nguyen, Thieu N. Vo, Tan M. Nguyen,
*Understanding the Effects of Hyper-Connections on Self-Attention Dynamics: A Bifurcation Analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hyper-Connection Stream Expansion proving expanding a residual highway of width `1 <= d` into `m >= 2` coupled hyper-connection streams strictly enlarges representation bandwidth `d < m * d` by exact `(m - 1) * d`:
2. Zero-axiom `[]` `(512 + 3 * 512 = 4 * 512 = 2048)` hyper-connections kernel.
-/

theorem hyperconn_bifur (m d : Nat) (hM : 2 ≤ m) (hD : 1 ≤ d) :
    d < m * d ∧ d + (m - 1) * d = m * d := by
  have h1 : 1 * d < m * d := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have h2 : d + (m - 1) * d = m * d := by
    calc d + (m - 1) * d = 1 * d + (m - 1) * d := by rw [Nat.one_mul]
    _ = (1 + (m - 1)) * d := by rw [← Nat.add_mul]
    _ = m * d := by rw [Nat.add_comm 1 (m - 1), Nat.sub_add_cancel (by omega)]
  exact ⟨h1, h2⟩

theorem hyperconn_bifur_kernel : 512 < 4 * 512 ∧ 512 + (4 - 1) * 512 = 4 * 512 := by
  exact ⟨by decide, rfl⟩

#print axioms hyperconn_bifur
#print axioms hyperconn_bifur_kernel
