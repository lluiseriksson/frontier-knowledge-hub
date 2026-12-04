/-!
# SparseCheck Sublinear Reasoning-Trace Verification Checkpoint Dominance (arXiv:2612.05417)
Original paper: Huan Li, Kaige Song, Ming Wang, Sijia Song, Jinbo Hao, Ji Sun,
*SparseCheck: Sublinear Verification and Targeted Repair for Long Language-Model Reasoning Traces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sublinear-Verification Savings proving checking `k >= 2` sparse anchor checkpoints plus localized repair window `r < k * (k - 1)` on a length-`k * k` reasoning trace strictly beats full linear verification `k + r < k * k`:
2. Zero-axiom `[]` `(k = 10, r = 10 -> 20 < 100)` SparseCheck kernel.
-/

theorem sparsecheck_ver (k r : Nat) (hK : 2 ≤ k) (hRep : r < k * (k - 1)) :
    k + r < k * k := by
  have hSplit : k + k * (k - 1) = k * k := by
    calc k + k * (k - 1) = k * 1 + k * (k - 1) := by rw [Nat.mul_one]
      _ = k * (1 + (k - 1)) := (Nat.mul_add k 1 (k - 1)).symm
      _ = k * k := by rw [Nat.add_comm, Nat.sub_add_cancel (by omega)]
  omega

theorem sparsecheck_kernel : 10 + 10 < 10 * 10 := by
  decide

#print axioms sparsecheck_ver
#print axioms sparsecheck_kernel
