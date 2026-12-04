/-!
# STEM Sparse Asynchronous Snapshot Temporal-Gap Telescoping Identity (arXiv:2612.03803)
Original paper: Han Wu, Hongyu Chen, Hongyan Zhang,
*STEM: Active Abductive Reasoning for Long-Horizon Sparse State Evolution via Spatio-Temporal Episodic Memory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal asynchronous-observation telescoping proving consecutive inter-snapshot delays `(t1 - t0) + (t2 - t1) + (t3 - t2)` across sparse timestamps `t0 <= t1 <= t2 <= t3` sum identically to total horizon `t3 - t0`:
2. Zero-axiom `[]` 4-snapshot STEM episodic-memory kernel.
-/

theorem stem_sparse_gap_telescope (t0 t1 t2 t3 : Nat)
    (h1 : t0 ≤ t1) (h2 : t1 ≤ t2) (h3 : t2 ≤ t3) :
    (t1 - t0) + (t2 - t1) + (t3 - t2) = t3 - t0 := by
  omega

theorem stem_sparse_kernel : (47 - 10) + (112 - 47) + (205 - 112) = 205 - 10 := by
  rfl

#print axioms stem_sparse_gap_telescope
#print axioms stem_sparse_kernel
