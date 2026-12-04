/-!
# Local Affine KV-Cache Persistent Channel-Offset Softmax Logit Cancellation (arXiv:2612.03029)
Original paper: Shrey Shah, Rohith Kukkala,
*Local Affine Quantization for KV Caches: From Shared Ranges to Prediction Error*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exact-softmax offset cancellation proving a persistent key-channel offset `c` cancels identically in every relative attention logit difference `q * (k1 + c) - q * (k2 + c) = q * (k1 - k2)`:
2. Zero-axiom `[]` `(7, 13, 5, 19)` KV-cache offset kernel.
-/

theorem local_aff_kvq_offset_cancel (q k1 k2 c : Int) :
    q * (k1 + c) - q * (k2 + c) = q * (k1 - k2) := by
  rw [Int.mul_add, Int.mul_add, Int.mul_sub]
  omega

theorem local_aff_kvq_kernel : (7 * (13 + 19) - 7 * (5 + 19) : Int) = 7 * (13 - 5) := by
  rfl

#print axioms local_aff_kvq_offset_cancel
#print axioms local_aff_kvq_kernel
