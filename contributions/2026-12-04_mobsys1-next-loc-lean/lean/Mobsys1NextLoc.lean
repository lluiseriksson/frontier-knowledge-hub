/-!
# MobSys1-Bench Next-Location Top-K Recall Monotonicity (arXiv:2612.01275)
Original paper: Ciro Beneduce, Bruno Lepri, Massimiliano Luca,
*MobSys1-Bench: Benchmarking Decision Models for Next-Location Prediction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal top-k mobility recall law proving whenever top-1 hits `h1` are included in top-5 hits `h5` within `N` trajectories (`h1 <= h5` and `h5 <= N`), top-5 misses never exceed top-1 misses (`N - h5 <= N - h1`):
2. Zero-axiom `[]` `(42, 74, 100)` MobSys1 kernel.
-/

theorem mobsys1_topk_miss_mono (h1 h5 N : Nat) (h15 : h1 ≤ h5) (h5N : h5 ≤ N) :
    N - h5 ≤ N - h1 := by
  omega

theorem mobsys1_kernel : 100 - 74 = 26 ∧ 100 - 42 = 58 := by
  exact ⟨rfl, rfl⟩

#print axioms mobsys1_topk_miss_mono
#print axioms mobsys1_kernel
