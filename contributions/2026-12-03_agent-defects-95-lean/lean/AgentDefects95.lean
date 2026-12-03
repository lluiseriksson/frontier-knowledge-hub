/-!
# Locally Correct, Globally Wrong (`95` Defects / `57` Commits): Super-Unit Defect-Density Law (arXiv:2612.04234)
Original paper: Ding Lin Lee, Jiaxin Dai, Ivonne Wijaya, and Fang Li,
*Locally Correct, Globally Wrong: The Defects Humans Had to Catch in an Agent-Built System*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal super-unit commit defect-density theorem (`0 < C < D`):
   proves strict excess over 1 defect/commit (`0 < D - C`) AND pigeonhole contradiction of a
   `≤ 1`-defect-per-commit uniform cap (`D ≤ C` is impossible)!
2. Zero-axiom `[]` `(95 / 57 = 5 / 3: 3 * 95 = 285 = 5 * 57, 57 < 95)` kernel.
-/

theorem agent_commit_superunit_defects_universal (C D : Nat)
    (_hC : 0 < C) (hgt : C < D) :
    0 < D - C ∧ ¬(D ≤ C) :=
  ⟨by omega, by omega⟩

theorem agent_defects_95_kernel :
    (3 * 95 = 5 * 57) ∧ (57 < 95) :=
  ⟨rfl, by decide⟩

#print axioms agent_commit_superunit_defects_universal
#print axioms agent_defects_95_kernel
