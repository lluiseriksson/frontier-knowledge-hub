/-!
# Semantic Query Engine Decision-Model Cascade Cost Savings (arXiv:2612.00949)
Original paper: Oktie Hassanzadeh, Long Vu, Dharmashankar Subramanian,
*Do Semantic Query Engines Need LLMs? An Experimental Study of Decision Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cascade cost-conservation identity proving routing `a <= d` rows to a cheaper decision model (`cDm <= cLlm`) saves exact `a * (cLlm - cDm)` compute over LLM-only evaluation:
2. Zero-axiom `[]` 82%-routing SQPE cascade kernel.
-/

theorem sqpe_cascade_savings (a d cDm cLlm : Nat) (had : a ≤ d) (hc : cDm ≤ cLlm) :
    (a * cDm + (d - a) * cLlm) + a * (cLlm - cDm) = d * cLlm := by
  have h1 : a * cDm + a * (cLlm - cDm) = a * cLlm := by
    rw [← Nat.mul_add]
    have h2 : cDm + (cLlm - cDm) = cLlm := by omega
    rw [h2]
  have h3 : a * cLlm + (d - a) * cLlm = d * cLlm := by
    rw [← Nat.add_mul]
    have h4 : a + (d - a) = d := by omega
    rw [h4]
  omega

theorem sqpe_cascade_kernel : (820 * 1 + 180 * 50) + 820 * (50 - 1) = 1000 * 50 := by
  rfl

#print axioms sqpe_cascade_savings
#print axioms sqpe_cascade_kernel
