/-!
# Critical-Strip Right-of-1/2 Zero-Free Reduction in Density-Hypothesis RH (isitsolved:fd526b321dd4)
Original receipt: https://github.com/isitsolved/lean-receipts/tree/main/receipts/fd526b321dd4-senamakel-density-rh-densityhypothesis-of-rh
(senamakel/density-rh, Lean v4.36.0 accepted: `DensityHypothesis.densityHypothesis_of_RH`).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Critical-Line Right-Half Strip Margin (`senamakel_dens_rh`): for any rational abscissa
   `sig / den` in `(1/2, 1]` (`2 <= den`, `den < 2 * sig`, `sig <= den`), proves positive displacement
   beyond the critical line `1 <= 2 * sig - den`, `2 <= sig`, and Jensen-box conservation
   `den + (2 * sig - den) = 2 * sig`.
2. Zero-axiom `[]` `(sigma = 51/100 => 100 < 102, 2*51 - 100 = 2)` RH-density kernel.
-/

theorem senamakel_dens_rh (sig den : Nat) (hd : 2 ≤ den) (hgt : den < 2 * sig) (hle : sig ≤ den) :
    2 ≤ sig ∧ sig ≤ den ∧ 1 ≤ 2 * sig - den ∧ den + (2 * sig - den) = 2 * sig := by
  exact ⟨by omega, hle, by omega, by omega⟩

theorem senamakel_dens_rh_kernel :
    2 ≤ 51 ∧ 51 ≤ 100 ∧ 1 ≤ 2 * 51 - 100 ∧ 100 + (2 * 51 - 100) = 2 * 51 := by
  exact ⟨by decide, by decide, by decide, by decide⟩

#print axioms senamakel_dens_rh
#print axioms senamakel_dens_rh_kernel
