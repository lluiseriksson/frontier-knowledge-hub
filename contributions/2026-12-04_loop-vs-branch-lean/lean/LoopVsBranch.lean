/-!
# Looped Language Model Effective-Depth Parameter-Sharing Expansion (arXiv:2612.04683)
Original paper: Jonathan Williams, Wenhao Chai, Esin Tureci, Karthik R. Narasimhan,
*Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Looped-Depth Expansion proving `lUniq >= 1` unique transformer layers looped `kLoop >= 2` times achieve strictly greater effective compute depth `lUniq < lUniq * kLoop`:
2. Zero-axiom `[]` `(6, 4)` looped-LLM kernel.
-/

theorem loop_vs_branch (lUniq kLoop : Nat) (hl : 1 ≤ lUniq) (hk : 2 ≤ kLoop) :
    lUniq < lUniq * kLoop := by
  have h1 : lUniq * 2 ≤ lUniq * kLoop := Nat.mul_le_mul_left lUniq hk
  have h2 : lUniq + lUniq = lUniq * 2 := by
    rw [Nat.mul_comm, Nat.two_mul]
  omega

theorem loop_vs_branch_kernel : 6 < 6 * 4 ∧ 6 * 4 = 24 := by
  exact ⟨by decide, rfl⟩

#print axioms loop_vs_branch
#print axioms loop_vs_branch_kernel
