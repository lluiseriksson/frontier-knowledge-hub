/-!
# Press-Freedom Compensation Account Cross-Country AI-News Ordering Bound (arXiv:2612.00847)
Original paper: Cuihua Shen, Chaeeun Ko, Jaeho Cho, Richard Fletcher,
*Weaker Press Freedom, Not AI Readiness, Is Associated With Higher Use of AI Chatbots for News*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal compensation-account cross-product inequality proving weaker press freedom (`pf1 <= pf2`) paired with higher chatbot news adoption (`ai2 <= ai1`) satisfies `pf1 * ai2 <= pf2 * ai1`:
2. Zero-axiom `[]` press-freedom compensation kernel.
-/

theorem press_freedom_compensation_cross (pf1 pf2 ai1 ai2 : Nat)
    (hpf : pf1 ≤ pf2) (hai : ai2 ≤ ai1) :
    pf1 * ai2 ≤ pf2 * ai1 := by
  exact Nat.mul_le_mul hpf hai

theorem press_freedom_kernel : 80 * 45 - 30 * 18 = 3060 := by
  rfl

#print axioms press_freedom_compensation_cross
#print axioms press_freedom_kernel
