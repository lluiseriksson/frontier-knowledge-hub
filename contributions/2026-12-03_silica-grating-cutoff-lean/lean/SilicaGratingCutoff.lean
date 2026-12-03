/-!
# All-Silica Columnar Diffraction Gratings: Subwavelength Cutoff & Order Bound (arXiv:2612.01650)
Original paper: Lucciano A. Letelier, Shih-Hui Gilbert Chang, Chia-Yuan Chang, Kestutis Staliunas, and Lina Grineviciute,
*Deposition Angle Controlled Growth of All-Silica Columnar Diffraction Gratings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal diffraction-grating propagation-cutoff hierarchy theorem:
   for optical wavelength `lam > 0`, grating period `Lam > 0`, and diffraction order `m >= 1`, proves:
   - Normal-incidence propagation (`lam <= Lam`) strictly implies Littrow propagation (`lam <= 2 * Lam`),
   - Subwavelength regime (`2 * Lam < lam`) forbids EVERY nonzero order `m >= 1` (`2 * Lam < m * lam`)!
2. Zero-axiom `[]` `(λ = 532 nm: Λ = 800 nm propagates; Λ = 200 nm has 2*200 = 400 < 532 evanescent)` kernel.
-/

theorem diffraction_grating_subwavelength_cutoff_universal (lam Lam m : Nat)
    (_hlam : 0 < lam) (hm : 1 ≤ m) :
    (lam ≤ Lam → lam ≤ 2 * Lam) ∧
    (2 * Lam < lam → 2 * Lam < m * lam) := by
  refine ⟨fun h => by omega, fun hsub => ?_⟩
  have h1 : 1 * lam ≤ m * lam := Nat.mul_le_mul_right lam hm
  simp only [Nat.one_mul] at h1
  omega

theorem silica_grating_cutoff_kernel :
    (532 ≤ 800) ∧ (532 ≤ 2 * 400) ∧ (2 * 200 < 532) :=
  ⟨by decide, by decide, by decide⟩

#print axioms diffraction_grating_subwavelength_cutoff_universal
#print axioms silica_grating_cutoff_kernel
