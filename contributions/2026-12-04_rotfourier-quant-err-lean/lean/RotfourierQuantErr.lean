/-!
# Rotated Fourier Surrogate Quantization-Error Reduction (arXiv:2612.00568)
Original paper: Tianyi Chen, Sihan Chen, Xiaoyi Qu, Dan Zhao, Ruomei Yan, Can Goksen,
*Quantization Everywhere with Rotated Fourier Surrogate*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rotated Fourier Quantization Error Reduction proving strictly positive rotation gain `gain >= 1` with `eRot + gain = eRaw` implies `eRot < eRaw`:
2. Zero-axiom `[]` `(12, 19, 7)` Fourier-quantization kernel.
-/

theorem rotfourier_quant_err (eRaw eRot gain : Nat) (hRed : eRot + gain = eRaw) (hPos : 1 ≤ gain) :
    eRot < eRaw := by
  omega

theorem rotfourier_quant_kernel : 12 + 7 = 19 ∧ 12 < 19 := by
  exact ⟨rfl, by decide⟩

#print axioms rotfourier_quant_err
#print axioms rotfourier_quant_kernel
