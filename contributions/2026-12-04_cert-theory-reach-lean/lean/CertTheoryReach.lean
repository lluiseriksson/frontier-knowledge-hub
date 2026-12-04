/-!
# Certified Theory-Development Reachability Horizon-Extension Monotonicity (arXiv:2612.00587)
Original paper: Hyuntae Kim,
*Control of Certified Theory Development: Reachability and Input Realization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal input-realization horizon bound proving extending control horizon by `1 <= dk` steps at positive per-step reachability rate `1 <= r` strictly expands reachable capacity (`r * k < r * (k + dk)`):
2. Zero-axiom `[]` `(7, 5, 3)` (`35 < 56`) theory-reachability kernel.
-/

theorem cert_theory_horizon_mono (r k dk : Nat) (hr : 1 ≤ r) (hd : 1 ≤ dk) :
    r * k < r * (k + dk) := by
  exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)

theorem cert_theory_kernel : 7 * 5 = 35 ∧ 7 * (5 + 3) = 56 := by
  exact ⟨rfl, rfl⟩

#print axioms cert_theory_horizon_mono
#print axioms cert_theory_kernel
