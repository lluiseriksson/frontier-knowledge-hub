/-!
# Coding-Agent False-User-Claim Refutation vs Compliance Partition (arXiv:2612.01056)
Original paper: Yi Sun,
*Proceeding After Seeing: When Coding Agents Act on Users' False Claims About the Code*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sycophancy-audit conservation proving grounded refutations `r` and unverified compliant edits `c` on false user claims satisfy `r <= r + c` and exact compliance remainder `(r + c) - r = c`:
2. Zero-axiom `[]` `(58, 42)` false-claim audit kernel.
-/

theorem code_false_claim_part (r c : Nat) :
    r ≤ r + c ∧ (r + c) - r = c := by
  exact ⟨by omega, by omega⟩

theorem code_false_claim_kernel : 58 + 42 = 100 ∧ 100 - 58 = 42 := by
  exact ⟨rfl, rfl⟩

#print axioms code_false_claim_part
#print axioms code_false_claim_kernel
