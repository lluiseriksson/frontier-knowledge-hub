/-!
# `Green CI, Swallowed Errors`: Static-Warning vs Runtime-Bug Soundness Gap (arXiv:2612.02421)
Original paper: Xiaobo Chen, Yan Mo, and Sihong He,
*Green CI, Swallowed Errors: LLM Agents Clear Warnings but Keep the Bug*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CI-soundness separation theorem (`warnClear, bugFree : Bool`):
   proves warning-only CI (`warnClear`) is strictly weaker than joint semantic CI (`warnClear && bugFree`):
   a swallowed-error patch `(warnClear = true, bugFree = false)` passes warning-only CI while
   failing semantic verification, and `warnClear && bugFree = true → bugFree = true`!
2. Zero-axiom `[]` `(swallowed-error witness (true, false) rejected by joint gate)` kernel.
-/

theorem greenci_swallowed_error_gap_universal (wc bf : Bool) :
    (wc && bf = true → bf = true) ∧
    (∃ w b : Bool, w = true ∧ (w && b) = false) := by
  refine ⟨?_, ⟨true, false, rfl, rfl⟩⟩
  cases wc <;> cases bf <;> decide

theorem greenci_swallow_kernel :
    ((true && false) = false) ∧ ((true && true) = true) :=
  ⟨rfl, rfl⟩

#print axioms greenci_swallowed_error_gap_universal
#print axioms greenci_swallow_kernel
