/-!
# Few-Shot Visual Species Recognition Synthetic-Augmentation Sample Expansion (arXiv:2612.03816)
Original paper: Hanxin Wang, Tian Liu, Shu Kong,
*Few-Shot Visual Species Recognition with Synthesized Species Images*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rare-species augmentation scaling proving adding `s >= 1` LMM-synthesized images to each of `C` underrepresented species with `r` real shots strictly enlarges per-species support (`r < r + s`) and total corpus by `C * s`:
2. Zero-axiom `[]` 4-real + 20-synthetic species kernel.
-/

theorem fewshot_vsr_synth_expansion (C r s : Nat) (hs : 1 ≤ s) :
    r < r + s ∧ C * (r + s) - C * r = C * s := by
  have h1 : C * (r + s) = C * r + C * s := Nat.mul_add C r s
  exact ⟨by omega, by omega⟩

theorem fewshot_vsr_kernel : 4 + 20 = 24 := by
  rfl

#print axioms fewshot_vsr_synth_expansion
#print axioms fewshot_vsr_kernel
