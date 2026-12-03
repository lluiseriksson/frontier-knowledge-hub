/-!
# `ReproBoundary` AI Paper Reproduction (`47` Tasks): Joint Execution+Validity Cap (arXiv:2612.03381)
Original paper: Suping Sun, Yelin Chen, Fanjin Zhang, Shu Zhao, Jie Tang, and Juanzi Li,
*ReproBoundary: How Reliably Can Coding Agents Reproduce AI Research Papers?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal joint-reproduction inclusion-exclusion theorem (`nboth ≤ nexec`, `nboth ≤ nval`, `nexec + nval ≤ N + nboth`):
   proves strict cap `nboth ≤ min nexec nval` AND inclusion-exclusion lower bound `nexec + nval - N ≤ nboth`!
2. Zero-axiom `[]` `(N = 47 tasks: exec = 35, valid = 22, both = 18 -> 18 ≤ 22 and 10 ≤ 18)` kernel.
-/

theorem reproboundary_joint_criterion_universal (N nexec nval nboth : Nat)
    (h1 : nboth ≤ nexec) (h2 : nboth ≤ nval) (hU : nexec + nval ≤ N + nboth) :
    nboth ≤ min nexec nval ∧ nexec + nval - N ≤ nboth := by
  rcases Nat.le_total nexec nval with h | h
  · rw [Nat.min_eq_left h]
    exact ⟨h1, by omega⟩
  · rw [Nat.min_eq_right h]
    exact ⟨h2, by omega⟩

theorem reprobound_47_kernel :
    (18 ≤ min 35 22) ∧ (35 + 22 - 47 ≤ 18) :=
  ⟨by decide, by decide⟩

#print axioms reproboundary_joint_criterion_universal
#print axioms reprobound_47_kernel
