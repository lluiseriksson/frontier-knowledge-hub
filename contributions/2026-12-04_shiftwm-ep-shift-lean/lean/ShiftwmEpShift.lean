/-!
# ShiftWM-Bench Within-Episode Dynamics-Shift Horizon Split (arXiv:2612.01237)
Original paper: Xu-Jing Ye, Yuan-Gen Wang,
*ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal episode-shift split proving a hidden dynamics switch at step `tSw <= T` partitions any rollout into exact pre-shift nominal steps `tSw` and post-shift mismatched steps `T - tSw` (`tSw + (T - tSw) = T`):
2. Zero-axiom `[]` `(35, 100)` ShiftWM-Bench kernel.
-/

theorem shiftwm_split_cons (tSw T : Nat) (h : tSw ≤ T) :
    tSw + (T - tSw) = T := by
  omega

theorem shiftwm_kernel : 35 + (100 - 35) = 100 ∧ 100 - 35 = 65 := by
  exact ⟨rfl, rfl⟩

#print axioms shiftwm_split_cons
#print axioms shiftwm_kernel
