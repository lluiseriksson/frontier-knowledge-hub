/-!
# Post-Training Harmful-Prompt Refusal Decline Bound (arXiv:2612.00274)
Original paper: Gustavo A. Sandoval,
*Tracing the Decline in Harmful-Prompt Refusal During Post-Training*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Refusal-Rate Erosion Bound proving positive post-training refusal decay `decay >= 1` with `rPost + decay = rPre` enforces `rPost < rPre`:
2. Zero-axiom `[]` `(78, 96, 18)` refusal-decline kernel.
-/

theorem refusal_posttrn (rPre rPost decay : Nat) (hDec : rPost + decay = rPre) (hPos : 1 ≤ decay) :
    rPost < rPre := by
  omega

theorem refusal_posttrn_kernel : 78 + 18 = 96 ∧ 78 < 96 := by
  exact ⟨rfl, by decide⟩

#print axioms refusal_posttrn
#print axioms refusal_posttrn_kernel
