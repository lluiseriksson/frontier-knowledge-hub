/-!
# Context Clash Cross-Tool Conflict Detector Limit Bound (arXiv:2612.00485)
Original paper: Aditi Patodiya,
*Context Clash: Prevalence and Limits of Lightweight Detectors for Cross-Tool Coding-Agent Instruction Conflicts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Conflict-Detector Recall Deficit Bound proving positive false-negative count `nMissed >= 1` with `nDetected + nMissed = nTotal` enforces `nDetected < nTotal`:
2. Zero-axiom `[]` `(64, 36, 100)` conflict-detector kernel.
-/

theorem ctx_clash_det_bnd (nDetected nMissed nTotal : Nat)
    (hPart : nDetected + nMissed = nTotal) (hMiss : 1 ≤ nMissed) :
    nDetected < nTotal := by
  omega

theorem ctx_clash_det_kernel : 64 + 36 = 100 ∧ 64 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms ctx_clash_det_bnd
#print axioms ctx_clash_det_kernel
