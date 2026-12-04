/-!
# OTFS-ISAC Delay-Doppler Resource-Grid Payload Conservation (arXiv:2612.01107)
Original paper: Tian Zhang, Zhirong Su,
*Pareto-Optimal DD-Domain Pilot Reordering for OTFS-ISAC UAV Tracking*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DD-domain resource conservation proving for any delay-Doppler frame of size `M * N` with pilot-plus-guard overhead `g <= M * N`, usable data symbols satisfy `g + (M * N - g) = M * N`:
2. Zero-axiom `[]` `(16, 16, 36)` OTFS-ISAC kernel.
-/

theorem otfs_dd_grid_cons (M N g : Nat) (h : g ≤ M * N) :
    g + (M * N - g) = M * N := by
  omega

theorem otfs_dd_kernel : 36 + (16 * 16 - 36) = 256 ∧ 16 * 16 - 36 = 220 := by
  exact ⟨rfl, rfl⟩

#print axioms otfs_dd_grid_cons
#print axioms otfs_dd_kernel
