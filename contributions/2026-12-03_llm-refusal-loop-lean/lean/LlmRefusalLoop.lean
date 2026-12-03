/-!
# The Refusal Loop in LLM Agent Authorization: False-Refusal Utility Shrinkage (arXiv:2612.01151)
Original paper: Duo Zhou,
*The Refusal Loop: When Enforcement Undermines Authorization in LLM Agent*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal false-refusal authorization-shrinkage & retry-loop cost theorem:
   for authorized action budget `S`, false-refusal count `F <= S`, and retry amplification `R >= 1`:
   - Remaining authorized utility `S - F` satisfies `S - F + F = S`,
   - Any nonzero false refusal (`1 <= F`) STRICTLY degrades authorization (`S - F < S`) AND strictly
     inflates total agent calls `S < S + F * R` under refusal-loop retries!
2. Zero-axiom `[]` `(S = 5 safe actions, F = 2 false refusals, R = 3 retries -> utility 3 < 5, calls 11 > 5)` kernel.
-/

theorem refusal_loop_authorization_shrinkage_universal (S F R : Nat)
    (hFpos : 1 ≤ F) (hF : F ≤ S) (hR : 1 ≤ R) :
    (S - F) + F = S ∧ S - F < S ∧ S < S + F * R := by
  have hFR : 1 ≤ F * R := Nat.mul_le_mul hFpos hR
  exact ⟨by omega, by omega, by omega⟩

theorem llm_refusal_loop_kernel :
    (5 - 2 < 5) ∧ (5 < 5 + 2 * 3) ∧ (5 + 2 * 3 = 11) :=
  ⟨by decide, by decide, rfl⟩

#print axioms refusal_loop_authorization_shrinkage_universal
#print axioms llm_refusal_loop_kernel
