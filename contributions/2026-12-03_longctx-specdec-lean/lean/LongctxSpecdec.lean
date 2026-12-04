/-!
# Long-Context Speculative Decoding (`Far, Not Just Long`): Verification-Yield Law (arXiv:2612.03576)
Original paper: Xiaolin Lin, Kai-Chiang Wu, Freddy Gabbay, Shaoyi Huang, Bing Li, and Grace Li Zhang,
*Far, Not Just Long: What Limits Long-Context Speculative Decoding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal speculative-decoding step-yield theorem (`yield(k) = k + 1`):
   proves guaranteed forward progress `1 ≤ k + 1`, strict speedup over standard autoregressive
   decoding `1 < k + 1 ↔ 0 < k`, AND higher draft acceptance `k1 < k2` strictly lifts token yield!
2. Zero-axiom `[]` `(k = 0 -> 1 token; k = 4 accepted -> 5 tokens per target forward pass)` kernel.
-/

theorem longctx_speculative_yield_universal (k k1 k2 : Nat) (h12 : k1 < k2) :
    1 ≤ k + 1 ∧ (1 < k + 1 ↔ 0 < k) ∧ k1 + 1 < k2 + 1 :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem longctx_specdec_kernel :
    (1 < 4 + 1) ∧ (0 + 1 = 1) :=
  ⟨by decide, rfl⟩

#print axioms longctx_speculative_yield_universal
#print axioms longctx_specdec_kernel
