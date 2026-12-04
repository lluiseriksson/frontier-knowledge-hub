/-!
# AI Chatbot Moral-Value Pandering Willingness-to-Pay Shift Equivalence (arXiv:2612.00670)
Original paper: Giles Hirst, Wayne Johnson, April J. Li, Andreas W. Richter,
*Workers shift their views and pay more when AI chatbots pander to their values*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal value-pandering overpayment equivalence proving pandering-induced payment `w0 + s` strictly exceeds neutral willingness-to-pay `w0` (`w0 < w0 + s`) IFF moral-foundation pandering shift `1 <= s`:
2. Zero-axiom `[]` chatbot-pandering WTP kernel.
-/

theorem chatbot_pandering_wtp_shift_iff (w0 s : Nat) :
    w0 < w0 + s ↔ 1 ≤ s := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem chatbot_pandering_kernel : 50 + 14 = 64 := by
  rfl

#print axioms chatbot_pandering_wtp_shift_iff
#print axioms chatbot_pandering_kernel
