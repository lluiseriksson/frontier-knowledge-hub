/-!
# HarnessNav-0 Interactive VLN Step-Budget Slack Conservation (arXiv:2612.01281)
Original paper: Yiei Wang, Delun Li, Rui Chen, Xueyao Wei, Xiheng Yu, Qi Wang,
*HarnessNav-0: A Generalizable Agentic Framework for Interactive Vision-Language Navigation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal interactive-navigation cap proving whenever navigation steps `sNav` plus interactive tool queries `sInt` stay within horizon `H` (`sNav + sInt <= H`), used steps plus remaining slack equal `H` (`(sNav + sInt) + (H - (sNav + sInt)) = H`):
2. Zero-axiom `[]` `(14, 4, 25)` HarnessNav-0 kernel.
-/

theorem harnessnav_budget_cons (sNav sInt H : Nat) (h : sNav + sInt ≤ H) :
    (sNav + sInt) + (H - (sNav + sInt)) = H := by
  omega

theorem harnessnav_kernel : (14 + 4) + (25 - (14 + 4)) = 25 ∧ 25 - 18 = 7 := by
  exact ⟨rfl, rfl⟩

#print axioms harnessnav_budget_cons
#print axioms harnessnav_kernel
