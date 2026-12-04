/-!
# Static-Analysis Unverifiable-Sanitizer Alert-Silencing Bound (arXiv:2612.00086)
Original paper: ZhiHong Liu, Shanhao Cao, Xiuli Ma, Minghao Huang, Shuyao Gao,
*What the Model Cannot See: Name-Based Trust Lets Unverifiable Sanitizers Silence True Alerts in LLM-Based Static-Analysis Triage*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Alert-Silencing Recall Bound proving positive silenced true alerts `nSil >= 1` under `nKept + nSil = nTrue` force `nKept < nTrue`:
2. Zero-axiom `[]` `(70, 30, 100)` static-analysis kernel.
-/

theorem sanit_trust_tria (nKept nSil nTrue : Nat)
    (hPart : nKept + nSil = nTrue) (hPos : 1 ≤ nSil) :
    nKept < nTrue := by
  omega

theorem sanit_trust_kernel : 70 + 30 = 100 ∧ 70 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms sanit_trust_tria
#print axioms sanit_trust_kernel
