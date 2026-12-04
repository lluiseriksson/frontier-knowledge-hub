/-!
# Paralinguistic SLM Warning-Elicited Preference-Margin Widening (arXiv:2612.05670)
Original paper: Hsiao-Ying Huang, Abdelrahman Mohamed, Hung-yi Lee,
*Heard but Not Spoken: Locating and Mitigating the Paralinguistic Bottleneck in Spoken Language Models with Warning-Elicited Preference Training*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Preference-Margin Expansion proving raising preferred paralinguistic reward (`w0 <= w1`) while suppressing dispreferred response (`l1 <= l0`, `l0 <= w0`) widens margin `w0 - l0 <= w1 - l1` by exact `(w1 - w0) + (l0 - l1)`:
2. Zero-axiom `[]` `((72 - 58 = 14) <= (84 - 52 = 32))` preference-training kernel.
-/

theorem para_bot_slm (w0 l0 w1 l1 : Nat)
    (hOrd : l0 ≤ w0) (hW : w0 ≤ w1) (hL : l1 ≤ l0) :
    w0 - l0 ≤ w1 - l1 ∧ (w1 - l1) - (w0 - l0) = (w1 - w0) + (l0 - l1) := by
  exact ⟨by omega, by omega⟩

theorem para_bot_slm_kernel : 72 - 58 ≤ 84 - 52 ∧ (84 - 52) - (72 - 58) = (84 - 72) + (58 - 52) := by
  exact ⟨by decide, rfl⟩

#print axioms para_bot_slm
#print axioms para_bot_slm_kernel
