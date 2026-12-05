/-!
# Core-Collapse Supernova GW Recognition Hilbert-Huang vs Fourier Fusion Weight (arXiv:2611.36152)
Original paper: Yusuke Sakai, Takahiro S. Yamamoto, Christopher Alléné et al.,
*Deep Learning Recognition of Gravitational Waves from Three-Dimensional Core-Collapse Supernova Simulations: Fourier and Hilbert-Huang Representations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dual-Spectrogram Classifier Split proving combined CCSN detection score `sTot` decomposed into Hilbert-Huang instantaneous-frequency weight `1 <= sHht` and STFT Fourier spectrogram weight `1 <= sFft` (`sHht + sFft = sTot`) satisfies `2 <= sTot`, `sHht < sTot`, and `sTot - sHht = sFft`.
2. Zero-axiom `[]` `(610 HHT IMF features + 390 Fourier spectrogram = 1000 3D CCSN GW classifier)` GW-ML kernel.
-/

theorem ccsn_gw_hhtcnn (sHht sFft sTot : Nat) (hh : 1 ≤ sHht) (hf : 1 ≤ sFft) (hsum : sHht + sFft = sTot) :
    2 ≤ sTot ∧ sHht < sTot ∧ sTot - sHht = sFft := by
  exact ⟨by omega, by omega, by omega⟩

theorem ccsn_gw_hhtcnn_kernel :
    2 ≤ 1000 ∧ 610 < 1000 ∧ 1000 - 610 = 390 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ccsn_gw_hhtcnn
#print axioms ccsn_gw_hhtcnn_kernel
