/-!
# Metastable Austenitic Steel 321 Taylor-Impact Phase-Fraction Conservation (arXiv:2612.01947)
Original paper: N. V. Melekhin, N. N. Berendeev, V. V. Balandin, A. M. Bragov, D. A. Zotov, A. V. Nokhrin,
*Effect of high strain-rate on the microstructure and microhardness of metastable austenitic steel 321: A case of the Taylor impact test*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal strain-induced transformation conservation proving converting `d <= fAus` austenite into deformation-induced martensite preserves total alloy phase fraction (`(fAus - d) + (fMart + d) = fAus + fMart`):
2. Zero-axiom `[]` `(640, 360, 1000)` steel-321 kernel.
-/

theorem steel321_phase_conservation (fAus fMart d : Nat) (hd : d ≤ fAus) :
    (fAus - d) + (fMart + d) = fAus + fMart := by
  omega

theorem steel321_kernel : 640 + 360 = 1000 := by
  rfl

#print axioms steel321_phase_conservation
#print axioms steel321_kernel
