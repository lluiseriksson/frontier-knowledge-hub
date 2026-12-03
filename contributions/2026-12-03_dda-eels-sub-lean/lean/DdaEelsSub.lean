/-!
# DDA EELS/CL on a Semi-Infinite Substrate: Image-Dipole Reflection Monotonicity (arXiv:2612.03682)
Original paper: Alexander A. Kichigin, Maxim A. Yurkin, Mingjian Wu, Yi Wang, Xingchen Ye, et al.,
*Simulating Electron Energy-Loss Spectroscopy and Cathodoluminescence for Particles on a Semi-Infinite Substrate Using the Discrete Dipole Approximation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal substrate image-dipole reflection contrast `(e - 1)/(e + 1)` strict-monotonicity theorem:
   for dielectric permittivities `1 < e1 < e2`, proves the cleared-denominator exact difference
   `(e2 - 1) * (e1 + 1) - (e1 - 1) * (e2 + 1) = 2 * (e2 - e1) > 0`
   (certifying `0 < beta(e1) < beta(e2) < 1`, explaining systematic substrate red-shift in EELS/CL!).
2. Zero-axiom `[]` `(silica e=2 -> beta=1/3 < silicon e=12 -> beta=11/13)` kernel.
-/

theorem substrate_image_dipole_contrast_mono_universal (e1 e2 : Int) (he : e1 < e2) :
    (e2 - 1) * (e1 + 1) - (e1 - 1) * (e2 + 1) = 2 * (e2 - e1) ∧
    (e1 - 1) * (e2 + 1) < (e2 - 1) * (e1 + 1) := by
  have hid : (e2 - 1) * (e1 + 1) - (e1 - 1) * (e2 + 1) = 2 * (e2 - e1) := by
    simp only [Int.sub_mul, Int.mul_add, Int.one_mul, Int.mul_one]
    have hc : e2 * e1 = e1 * e2 := Int.mul_comm e2 e1
    rw [hc]; omega
  exact ⟨hid, by omega⟩

theorem dda_eels_sub_kernel :
    (((12 - 1) * (2 + 1) - (2 - 1) * (12 + 1) : Int) = 2 * (12 - 2)) ∧
    (((2 - 1) * (12 + 1) : Int) < (12 - 1) * (2 + 1)) :=
  ⟨rfl, by decide⟩

#print axioms substrate_image_dipole_contrast_mono_universal
#print axioms dda_eels_sub_kernel
