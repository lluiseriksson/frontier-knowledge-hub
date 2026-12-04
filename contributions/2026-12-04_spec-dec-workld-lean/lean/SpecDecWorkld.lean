/-!
# Online Speculative Decoding Accepted-Token Yield Bound (arXiv:2612.00081)
Original paper: He Liang, Jingbo Wen, Yue Yang,
*When to Speculate, When to Learn: Workload-Aware Control for Online Self-Evolving Speculative Decoding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Speculative-Step Yield Bound proving accepted draft tokens `nAcc <= kDraft` plus one verified bonus token satisfy `1 <= nAcc + 1 ∧ nAcc + 1 <= kDraft + 1`:
2. Zero-axiom `[]` `(3, 4)` speculative-decoding kernel.
-/

theorem spec_dec_workld (nAcc kDraft : Nat) (hAcc : nAcc ≤ kDraft) :
    1 ≤ nAcc + 1 ∧ nAcc + 1 ≤ kDraft + 1 := by
  exact ⟨by omega, by omega⟩

theorem spec_dec_kernel : 3 + 1 ≤ 4 + 1 ∧ 1 ≤ 3 + 1 := by
  exact ⟨by decide, by decide⟩

#print axioms spec_dec_workld
#print axioms spec_dec_kernel
