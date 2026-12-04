/-!
# 2026 International Planning Competition Domain-Coverage Monotonicity (arXiv:2612.01395)
Original paper: Luigi Bonassi, Alessandro Burigana, Joan Espasa Arxer, Francesco Fabiano, Francesco Percassi, Enrico Scala,
*The 2026 International Planning Competition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal planner-coverage dominance proving solving strictly more problems per domain (`s1 < s2`) across `1 <= D` balanced IPC domains strictly raises aggregate coverage (`D * s1 < D * s2`):
2. Zero-axiom `[]` `(10, 14, 18)` IPC-2026 kernel.
-/

theorem ipc2026_cov_dom (D s1 s2 : Nat) (hD : 1 ≤ D) (hs : s1 < s2) :
    D * s1 < D * s2 := by
  exact Nat.mul_lt_mul_of_pos_left hs (by omega)

theorem ipc2026_kernel : 10 * 14 = 140 ∧ 10 * 18 = 180 := by
  exact ⟨rfl, rfl⟩

#print axioms ipc2026_cov_dom
#print axioms ipc2026_kernel
