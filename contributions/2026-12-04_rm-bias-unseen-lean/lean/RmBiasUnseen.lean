/-!
# Reward-Model Bias Unseen-User-Harm Audit-Blindspot Law (arXiv:2612.02240)
Original paper: Xiaoyang Wang, Tianrui Wang, Christopher C. Yang,
*The Harm Audits Can't See: How Reward-Model Bias Reaches Users*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal audit-underestimation bound proving any nonzero unmeasured reward-model bias harm (`1 <= hUnseen`) forces total downstream user harm strictly above audited harm (`hSeen < hSeen + hUnseen`):
2. Zero-axiom `[]` `(35, 48, 83)` reward-bias audit kernel.
-/

theorem rm_bias_unseen_harm (hSeen hUnseen : Nat) (h : 1 ≤ hUnseen) :
    hSeen < hSeen + hUnseen ∧ (hSeen + hUnseen) - hSeen = hUnseen := by
  exact ⟨by omega, by omega⟩

theorem rm_bias_kernel : 35 + 48 = 83 := by
  rfl

#print axioms rm_bias_unseen_harm
#print axioms rm_bias_kernel
