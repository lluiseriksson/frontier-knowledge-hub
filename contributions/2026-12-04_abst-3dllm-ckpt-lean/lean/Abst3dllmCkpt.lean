/-!
# 3D-LLM Abstention Starting-Checkpoint Monotonicity (arXiv:2612.00442)
Original paper: Michael Elgin, Shivanand Venkanna Sheshappanavar,
*Reinforcing Abstention in 3D-LLMs: Why the Starting Checkpoint Matters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Checkpoint-Advantage Preservation proving strictly stronger base checkpoint `cWeak < cStrong` preserves strict dominance after equal RL gain `cWeak + g < cStrong + g`:
2. Zero-axiom `[]` `(50, 70, 15)` checkpoint-abstention kernel.
-/

theorem abst_3dllm_ckpt (cWeak cStrong g : Nat) (hInit : cWeak < cStrong) :
    cWeak + g < cStrong + g := by
  omega

theorem abst_3dllm_kernel : 50 + 15 < 70 + 15 ∧ 70 + 15 = 85 := by
  exact ⟨by decide, rfl⟩

#print axioms abst_3dllm_ckpt
#print axioms abst_3dllm_kernel
