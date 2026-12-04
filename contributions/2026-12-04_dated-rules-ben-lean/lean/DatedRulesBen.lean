/-!
# AI-Assisted Benefits Eligibility Dated-Rule Staleness Partition (arXiv:2612.04685)
Original paper: Shirshak Jung Thapa,
*Rewriting the Past: How an AI-Assisted Benefits Model Handles Dated Rules*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Policy-Staleness Partition proving positive outdated-rule citations `nStale >= 1` under `nCurr + nStale = nCases` enforce `nCurr < nCases`:
2. Zero-axiom `[]` `(84, 16, 100)` dated-rules kernel.
-/

theorem dated_rules_ben (nCurr nStale nCases : Nat)
    (hPart : nCurr + nStale = nCases) (hPos : 1 ≤ nStale) :
    nCurr < nCases := by
  omega

theorem dated_rules_kernel : 84 + 16 = 100 ∧ 84 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms dated_rules_ben
#print axioms dated_rules_kernel
