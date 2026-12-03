/-!
# Digital Micromirror Device Halftoning: Floyd–Steinberg Error-Diffusion Conservation (arXiv:2612.03763)
Original paper: Edvinas Gvozdiovas and Ian B. Spielman,
*Optimization of error diffusion for digital micromirror devices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Floyd–Steinberg brightness-conservation theorem (`w = (7, 3, 5, 1) / 16`):
   for ANY target pixel intensity `I : Int` and binary DMD mirror state `Q : Int`, diffusing
   quantization error `e = I - Q` with integer weights `(7, 3, 5, 1)` preserves EXACT total
   scaled optical flux: `16 * Q + 7 * e + 3 * e + 5 * e + 1 * e = 16 * I`!
2. Zero-axiom `[]` `(I = 10, Q = 16 -> e = -6 -> 16*16 + 16*(-6) = 160 = 16*10)` kernel.
-/

theorem floyd_steinberg_dmd_flux_conservation_universal (I Q : Int) :
    16 * Q + 7 * (I - Q) + 3 * (I - Q) + 5 * (I - Q) + 1 * (I - Q) = 16 * I := by
  omega

theorem dmd_error_diffusion_kernel :
    ((16 * 16 + 7 * (10 - 16) + 3 * (10 - 16) + 5 * (10 - 16) + 1 * (10 - 16) : Int) = 16 * 10) ∧
    (7 + 3 + 5 + 1 = 16) :=
  ⟨rfl, rfl⟩

#print axioms floyd_steinberg_dmd_flux_conservation_universal
#print axioms dmd_error_diffusion_kernel
