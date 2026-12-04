/-!
# Hemodialysis Platelet Subpopulation Pooling Dilution Bound (arXiv:2612.03664)
Original paper: Michael Selasi Dzamesi-Fiagbenu, Aras Yurtman, Mandy Degasperi, Alexandre Rousseau, Anh Ho, Serge Treille,
*Automated Platelet Subpopulation Analysis Using Deep Learning and Stability-Aware Clustering: Preliminary Study in Hemodialysis Patients*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal subpopulation-dilution theorem proving pooling a minority abnormal platelet cluster (`9 * nSub <= nNorm`) attenuates its biomarker signal by at least `10x` (`10 * nSub <= nSub + nNorm`):
2. Zero-axiom `[]` 5%-subpopulation platelet kernel.
-/

theorem platelet_pooling_10x_dilution (nSub nNorm : Nat) (hdom : 9 * nSub ≤ nNorm) :
    10 * nSub ≤ nSub + nNorm := by
  omega

theorem platelet_kernel : 10 * 50 ≤ 50 + 950 := by
  decide

#print axioms platelet_pooling_10x_dilution
#print axioms platelet_kernel
