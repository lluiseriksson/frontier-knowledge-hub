/-!
# THESEUS Young-Stellar-Object Gamma-Ray Megaflare Energy-Excess Bound (arXiv:2611.40721)
Original paper: Nóra Varga, Áron Juhász, L. Viktor Tóth,
*Exploring Young Stellar Variability with THESEUS: Multi-wavelength Synergies and Gamma-ray Megaflare Prospects*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal YSO Megaflare Contrast proving megaflare energy release `eMega` strictly exceeding typical X-ray flare energy `1 <= eBase` (`eBase < eMega`) yields excess `1 ≤ eMega - eBase`, `eMega - eBase < eMega`, and `(eMega - eBase) + eBase = eMega`.
2. Zero-axiom `[]` `(120 megaflare - 20 typical = 100 excess)` THESEUS YSO kernel.
-/

theorem theseus_yso_fl (eMega eBase : Nat) (hb : 1 ≤ eBase) (hlt : eBase < eMega) :
    1 ≤ eMega - eBase ∧ eMega - eBase < eMega ∧ (eMega - eBase) + eBase = eMega := by
  exact ⟨by omega, by omega, by omega⟩

theorem theseus_yso_fl_kernel :
    1 ≤ 120 - 20 ∧ 120 - 20 < 120 ∧ (120 - 20) + 20 = 120 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms theseus_yso_fl
#print axioms theseus_yso_fl_kernel
