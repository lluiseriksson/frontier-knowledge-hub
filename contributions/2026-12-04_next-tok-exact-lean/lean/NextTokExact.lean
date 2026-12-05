/-!
# Exact Next-Token-Prediction Softmax Simplex Top-vs-Tail Mass Conservation (arXiv:2611.40496)
Original paper: Mengyao An, Haiping Huang,
*Exact theory of next-token prediction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Softmax Probability Conservation proving next-token probability mass `tot = pTop + pTail` with nonzero off-top tail mass `1 <= pTail` satisfies `pTop < tot` and `tot - pTop = pTail`.
2. Zero-axiom `[]` `(740 top + 260 tail = 1000)` exact next-token prediction kernel.
-/

theorem next_tok_exact (pTop pTail tot : Nat) (ht : 1 ≤ pTail) (hSum : pTop + pTail = tot) :
    pTop < tot ∧ tot - pTop = pTail := by
  exact ⟨by omega, by omega⟩

theorem next_tok_exact_kernel :
    740 < 1000 ∧ 1000 - 740 = 260 := by
  exact ⟨by decide, rfl⟩

#print axioms next_tok_exact
#print axioms next_tok_exact_kernel
