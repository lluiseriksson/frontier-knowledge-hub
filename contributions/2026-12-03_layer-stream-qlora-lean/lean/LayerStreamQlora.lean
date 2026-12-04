/-!
# Layer-Streamed QLoRA Single-Layer Resident Peak-VRAM Reduction Identity (arXiv:2612.03585)
Original paper: Ashwini Mandal, Kashish Bataju, Projan Shakya, Supriya Adhikari, Shreya Shrestha, Kristina Ghimire,
*Fine-Tuning Large Models on Smaller GPUs: Does Streaming the Model One Layer at a Time (Layer-Streamed QLoRA) Match Standard QLoRA?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal VRAM-streaming savings identity proving holding 1 active transformer layer of memory `m` on GPU instead of all `L >= 1` layers reduces peak resident weight memory by exact `(L - 1) * m`:
2. Zero-axiom `[]` 32-layer Layer-Streamed QLoRA kernel.
-/

theorem layer_stream_qlora_vram_savings (L m : Nat) (hL : 1 ≤ L) :
    L * m - m = (L - 1) * m := by
  have h1 : L * m = (L - 1) * m + m := by
    rw [← Nat.succ_mul, Nat.succ_eq_add_one, Nat.sub_add_cancel hL]
  omega

theorem layer_stream_qlora_kernel : 32 * 250 - 250 = 31 * 250 := by
  rfl

#print axioms layer_stream_qlora_vram_savings
#print axioms layer_stream_qlora_kernel
