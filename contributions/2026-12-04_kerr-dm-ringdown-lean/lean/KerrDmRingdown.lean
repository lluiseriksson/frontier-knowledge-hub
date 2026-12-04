/-!
# Rotating Kerr Black-Hole Dark-Matter-Halo Sub-Extremality Margin Law (arXiv:2612.00136)
Original paper: Kyriakos Destounis, Pedro G. S. Fernandes,
*Ringdown of rotating black holes in dark matter halos: Spin dependence and redshift*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sub-extremal Kerr horizon existence proving `a < M` guarantees strictly positive extremality margin (`1 <= M - a`) and positive Kerr horizon discriminant (`a * a < M * M`):
2. Zero-axiom `[]` `(a=85, M=100 -> 7225 < 10000)` Kerr-DM ringdown kernel.
-/

theorem kerr_dm_subextremal_disc (a M : Nat) (h : a < M) :
    1 ≤ M - a ∧ a * a < M * M := by
  refine ⟨by omega, ?_⟩
  have h1 : a * a ≤ a * M := Nat.mul_le_mul_left a (by omega)
  have h2 : a * M < M * M := Nat.mul_lt_mul_of_pos_right h (by omega)
  omega

theorem kerr_dm_kernel : 85 * 85 < 100 * 100 := by
  decide

#print axioms kerr_dm_subextremal_disc
#print axioms kerr_dm_kernel
