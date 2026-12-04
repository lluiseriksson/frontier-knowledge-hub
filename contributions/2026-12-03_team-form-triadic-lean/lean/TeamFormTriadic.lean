/-!
# Collaborative Team Formation Superlinear Pairwise-Tie Scaling Bound (arXiv:2612.00279)
Original paper: Aubree Xia, Jiarui Xia, Noshir Contractor, Diego Gomez-Zara,
*Who Collaborates with Whom? Comparing Team Formation Across Collaborative Settings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal team-clique tie bound proving every team of size `k >= 4` induces strictly more pairwise collaboration ties than members (`2 * k < k * (k - 1)`):
2. Zero-axiom `[]` 6-member team-formation kernel.
-/

theorem team_ties_exceed_members (k : Nat) (hk : 4 ≤ k) :
    2 * k < k * (k - 1) := by
  have h1 : k * 2 < k * (k - 1) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_comm] at h1
  exact h1

theorem team_form_kernel : 2 * 6 < 6 * (6 - 1) ∧ 6 * 5 / 2 = 15 := by
  exact ⟨by decide, rfl⟩

#print axioms team_ties_exceed_members
#print axioms team_form_kernel
