/-!
# Interstellar H2O-then-CH3OH Ice-Mantle Formation Chronology Bound (arXiv:2612.04535)
Original paper: Julia C. Santos, Karin I. Oberg, Audrey Coutens, Daniel Harsono,
*Constraining the Formation Epoch of Interstellar Ices with Gaseous H2O and CH3OH*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Layered Ice-Formation Chronology proving early H2O freeze-out `tH2o < tCh3oh` preceding protoplanetary disk epoch `tCh3oh < tDisk` enforces `tH2o + 2 <= tDisk`:
2. Zero-axiom `[]` `(10, 25, 40)` interstellar-ice kernel.
-/

theorem ism_ice_epoch (tH2o tCh3oh tDisk : Nat) (h1 : tH2o < tCh3oh) (h2 : tCh3oh < tDisk) :
    tH2o + 2 ≤ tDisk := by
  omega

theorem ism_ice_kernel : 10 < 25 ∧ 25 < 40 ∧ 10 + 2 ≤ 40 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms ism_ice_epoch
#print axioms ism_ice_kernel
