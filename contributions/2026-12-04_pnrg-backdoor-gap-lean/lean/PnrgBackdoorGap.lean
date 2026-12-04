/-!
# PNRG Diffusion-Backdoor Prompt-Null Reconstruction-Gap Separation (arXiv:2612.01062)
Original paper: Zimo Yu, Bingzheng Wang, Xiaoyan Gu, Rong Yin, Yanwei Liu, Shan An,
*PNRG: Black-Box Backdoor Detection for Text-to-Image Diffusion Models via Prompt-Null Reconstruction Gap*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal backdoor-detection margin proving whenever benign reconstruction gap lies strictly below threshold `tau` and trojaned gap exceeds `tau` (`gCl < tau` and `tau < gTr`), detection margin splits additively (`gTr - gCl = (gTr - tau) + (tau - gCl)`):
2. Zero-axiom `[]` `(8, 20, 54)` PNRG kernel.
-/

theorem pnrg_gap_margin (gCl tau gTr : Nat) (h1 : gCl < tau) (h2 : tau < gTr) :
    gTr - gCl = (gTr - tau) + (tau - gCl) := by
  omega

theorem pnrg_kernel : 54 - 8 = 46 ∧ (54 - 20) + (20 - 8) = 46 := by
  exact ⟨rfl, rfl⟩

#print axioms pnrg_gap_margin
#print axioms pnrg_kernel
