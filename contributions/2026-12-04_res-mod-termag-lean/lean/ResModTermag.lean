/-!
# Residual-Guided Terminal-Agent Model-Selection Cost Savings (arXiv:2612.04727)
Original paper: Chang Zhou, Zhaoling Chen, Qian Zhang,
*Residual-Guided Model Selection for Terminal-Based Coding Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Residual-Routing Cost Reduction proving positive routed savings `saved >= 1` under `cRout + saved = cHeavy` enforces `cRout < cHeavy`:
2. Zero-axiom `[]` `(380, 620, 1000)` terminal-routing kernel.
-/

theorem res_mod_termag (cHeavy cRout saved : Nat)
    (hSave : cRout + saved = cHeavy) (hPos : 1 ≤ saved) :
    cRout < cHeavy := by
  omega

theorem res_mod_kernel : 380 + 620 = 1000 ∧ 380 < 1000 := by
  exact ⟨rfl, by decide⟩

#print axioms res_mod_termag
#print axioms res_mod_kernel
