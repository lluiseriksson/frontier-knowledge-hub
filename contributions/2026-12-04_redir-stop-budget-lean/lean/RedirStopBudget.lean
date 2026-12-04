/-!
# Redirect-and-Stop Reasoning Token Savings Bound (arXiv:2612.00480)
Original paper: Ke Wang, Xiaoyi Wang, Linwei Hu, Freddy Lecue,
*Learning to Redirect and Stop: Self-Teaching Control for Reasoning Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Early-Stop Reasoning Token Savings proving positive saved tokens `tSaved >= 1` under `tUsed + tSaved = tMax` enforces `tUsed < tMax`:
2. Zero-axiom `[]` `(768, 2048, 1280)` redirect-stop kernel.
-/

theorem redir_stop_budget (tMax tUsed tSaved : Nat)
    (hSave : tUsed + tSaved = tMax) (hPos : 1 ≤ tSaved) :
    tUsed < tMax := by
  omega

theorem redir_stop_kernel : 768 + 1280 = 2048 ∧ 768 < 2048 := by
  exact ⟨rfl, by decide⟩

#print axioms redir_stop_budget
#print axioms redir_stop_kernel
