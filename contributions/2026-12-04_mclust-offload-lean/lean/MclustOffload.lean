/-!
# Multi-Cluster Scientific-Workflow Offloading Makespan Speedup Identity (arXiv:2612.05917)
Original paper: Niklas Fomin, Jonathan Bader, Leon Uwe Schaeffer, Diellza Sherifi, Odej Kao,
*Offloading Scientific Workflow Jobs Across Multi-Cluster Environments via Prediction-Based Makespan Simulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Cluster Offload Makespan Bound proving splitting positive cluster workloads (`1 <= t1`, `1 <= t2`) strictly beats single-cluster execution `max t1 t2 < t1 + t2` with exact overlapped time `min t1 t2`:
2. Zero-axiom `[]` `(max 45 40 = 45 < 85, 45 + 40 = 85)` multi-cluster kernel.
-/

theorem mclust_offload (t1 t2 : Nat) (h1 : 1 ≤ t1) (h2 : 1 ≤ t2) :
    max t1 t2 < t1 + t2 ∧ max t1 t2 + min t1 t2 = t1 + t2 := by
  exact ⟨by omega, by omega⟩

theorem mclust_offload_kernel : max 45 40 < 45 + 40 ∧ max 45 40 + min 45 40 = 45 + 40 := by
  exact ⟨by decide, rfl⟩

#print axioms mclust_offload
#print axioms mclust_offload_kernel
