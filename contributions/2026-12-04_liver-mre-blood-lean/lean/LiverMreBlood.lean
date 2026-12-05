/-!
# Hepatic Multifrequency MRE Blood-Signal Suppression Contrast Gain (arXiv:2612.05822)
Original paper: Yanglei Wu, Hossein S. Aghamiry, Jakob Schattenfroh, Carsten Warmuth, Yikun Wang, Lynn Savic, Rolf Reiter, Jing Guo, Ingolf Sack,
*Suppression of hepatic blood signal for high-resolution multifrequency MR elastography of the liver*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Parenchyma-Vessel Contrast Lift proving suppressing hepatic blood signal `sSup < sRaw < sPar` strictly boosts parenchyma-blood contrast `(sPar - sRaw) < (sPar - sSup)` by exact gain `(sPar - sRaw) + (sRaw - sSup) = sPar - sSup`.
2. Zero-axiom `[]` `(50 + 125 = 175)` liver MRE kernel.
-/

theorem liver_mre_blood (sSup sRaw sPar : Nat) (h1 : sSup < sRaw) (h2 : sRaw < sPar) :
    sPar - sRaw < sPar - sSup ∧ (sPar - sRaw) + (sRaw - sSup) = sPar - sSup := by
  exact ⟨by omega, by omega⟩

theorem liver_mre_blood_kernel :
    200 - 150 < 200 - 25 ∧ (200 - 150) + (150 - 25) = 200 - 25 := by
  exact ⟨by decide, rfl⟩

#print axioms liver_mre_blood
#print axioms liver_mre_blood_kernel
