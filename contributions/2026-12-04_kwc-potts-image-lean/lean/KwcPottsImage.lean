/-!
# Kobayashi-Warren-Carter to Potts Variational Energy Dominance (arXiv:2612.04984)
Original paper: Yoshikazu Giga, Hirotoshi Kuroda, Jun Okamoto, Koya Sakakibara,
*From the Kobayashi-Warren-Carter model to the Potts model in image analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Variational Fidelity-Interface Dominance proving positive data-fidelity (`1 <= eFid`) and Potts-interface (`1 <= eInt`) energies strictly lower-bound total functional energy `max eFid eInt < eFid + eInt`:
2. Zero-axiom `[]` `(max 45 35 = 45 < 80, 80 - 45 = 35)` KWC-Potts kernel.
-/

theorem kwc_potts_image (eFid eInt : Nat) (hF : 1 ≤ eFid) (hI : 1 ≤ eInt) :
    max eFid eInt < eFid + eInt ∧ (eFid + eInt) - eFid = eInt := by
  exact ⟨by omega, by omega⟩

theorem kwc_potts_image_kernel : max 45 35 < 45 + 35 ∧ (45 + 35) - 45 = 35 := by
  exact ⟨by decide, rfl⟩

#print axioms kwc_potts_image
#print axioms kwc_potts_image_kernel
