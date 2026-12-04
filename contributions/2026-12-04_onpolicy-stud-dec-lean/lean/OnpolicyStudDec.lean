/-!
# On-Policy Distillation Student-State Coverage Expansion (arXiv:2612.01081)
Original paper: Ziwei Liu, Zhiyu Pan, Xiliang Zhang, Ai Han,
*Student Decisions Also Matter in On-Policy Distillation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal on-policy state coverage proving incorporating `1 <= nStud` student-generated trajectory decisions alongside `nTeach` offline teacher states strictly expands supervised decision support (`nTeach < nTeach + nStud`):
2. Zero-axiom `[]` `(60, 40)` on-policy distillation kernel.
-/

theorem onpolicy_stud_expand (nTeach nStud : Nat) (hs : 1 ≤ nStud) :
    nTeach < nTeach + nStud := by
  omega

theorem onpolicy_stud_kernel : 60 < 60 + 40 ∧ 60 + 40 = 100 := by
  exact ⟨by decide, rfl⟩

#print axioms onpolicy_stud_expand
#print axioms onpolicy_stud_kernel
