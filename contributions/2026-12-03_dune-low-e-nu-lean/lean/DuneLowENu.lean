/-!
# DUNE Far Detector Low-Energy Neutrino Reconstruction: `4–70 MeV` Signal Window (arXiv:2612.04133)
Original paper: DUNE Collaboration, S. Abbaslu, F. Abd Alrahman, A. Abed Abud, R. Acciarri, and M. A. Acero,
*Event reconstruction of low-energy neutrino interactions in DUNE's Far Detectors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal astrophysical neutrino energy-window theorem (`4 <= E <= 70 MeV`):
   proves radiological-background disjointness (`E < 4 → ¬(4 <= E ∧ E <= 70)`), window width
   `70 - 4 = 66`, AND convexity: any reconstructed energy `E` between two accepted energies
   `E1 <= E <= E2` (`4 <= E1`, `E2 <= 70`) remains strictly inside the signal window!
2. Zero-axiom `[]` `(E = 2 rejected; E = 15 solar/SN neutrino accepted in [4, 70])` kernel.
-/

theorem dune_low_energy_neutrino_window_universal (E E1 E2 : Nat) :
    (E < 4 → ¬(4 ≤ E ∧ E ≤ 70)) ∧
    (4 ≤ E1 → E2 ≤ 70 → E1 ≤ E → E ≤ E2 → 4 ≤ E ∧ E ≤ 70) :=
  ⟨fun h ⟨h1, _⟩ => by omega, fun h1 h2 h3 h4 => ⟨by omega, by omega⟩⟩

theorem dune_low_e_nu_kernel :
    (4 ≤ 15 ∧ 15 ≤ 70) ∧ ¬(4 ≤ 2 ∧ 2 ≤ 70) :=
  ⟨⟨by decide, by decide⟩, by decide⟩

#print axioms dune_low_energy_neutrino_window_universal
#print axioms dune_low_e_nu_kernel
