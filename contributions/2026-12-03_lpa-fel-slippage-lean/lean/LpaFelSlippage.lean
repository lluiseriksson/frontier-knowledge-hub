/-!
# Laser-Plasma-Accelerator Free-Electron Lasers: Critical Optical Slippage Length (arXiv:2612.03705)
Original paper: A. H. Lumpkin and H. P. Freund,
*Identification of Critical Slippage Effects on Laser-Plasma-Accelerator Driven Free-Electron Lasers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FEL optical-slippage growth & critical bunch-length theorem (`Lslip = Nu * lam`):
   for resonant wavelength `lam > 0`, ultra-short bunch length `Lb`, and undulator periods
   `Nu1 < Nu2`, proves strictly increasing slippage `Nu1 * lam < Nu2 * lam`, AND once slippage
   exceeds bunch length (`Lb < Nu1 * lam`), any longer undulator remains slippage-limited (`Lb < Nu2 * lam`)!
2. Zero-axiom `[]` `(lam = 200 nm, Lb = 5000 nm: Nu = 20 -> 4000 <= 5000; Nu = 40 -> 8000 > 5000)` kernel.
-/

theorem lpa_fel_critical_slippage_universal (lam Lb Nu1 Nu2 : Nat)
    (hlam : 0 < lam) (hNu : Nu1 < Nu2) :
    Nu1 * lam < Nu2 * lam ∧
    (Lb < Nu1 * lam → Lb < Nu2 * lam) := by
  have h1 : Nu1 * lam < Nu2 * lam := Nat.mul_lt_mul_of_pos_right hNu hlam
  exact ⟨h1, fun h => by omega⟩

theorem lpa_fel_slippage_kernel :
    (20 * 200 ≤ 5000) ∧ (5000 < 40 * 200) :=
  ⟨by decide, by decide⟩

#print axioms lpa_fel_critical_slippage_universal
#print axioms lpa_fel_slippage_kernel
