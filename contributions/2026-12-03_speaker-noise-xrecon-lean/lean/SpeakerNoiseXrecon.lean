/-!
# Noise Disentanglement Cross-Reconstruction Conservation Laws (arXiv:2612.01910)
Original paper: Chong-Xin Gan, Youzhi Tu, Zhe Li, Zezhong Jin, Lishi Zuo, Man-Wai Mak,
*Noise Disentanglement via Cross-Reconstruction for Noise-Robust Speaker Verification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal additive cross-reconstruction conservation (`(s1 + n2) + (s2 + n1) = (s1 + n1) + (s2 + n2)`) and exact noise-invariant speaker contrast `(s1 + n2) - (s2 + n2) = s1 - s2`:
2. Zero-axiom `[]` cross-reconstruction kernel.
-/

theorem xrecon_sum_conservation (s1 n1 s2 n2 : Int) :
    (s1 + n2) + (s2 + n1) = (s1 + n1) + (s2 + n2) := by
  omega

theorem xrecon_speaker_contrast_invariance (s1 s2 n : Int) :
    (s1 + n) - (s2 + n) = s1 - s2 := by
  omega

theorem xrecon_kernel :
    ((7 + 4 : Int) + (-3 + (-2)) = (7 + (-2)) + (-3 + 4)) := by
  decide

#print axioms xrecon_sum_conservation
#print axioms xrecon_speaker_contrast_invariance
#print axioms xrecon_kernel
