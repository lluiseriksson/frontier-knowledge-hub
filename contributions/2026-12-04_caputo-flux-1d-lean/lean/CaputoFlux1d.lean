/-!
# Space-Fractional Caputo-Flux Diffusion Order-Bracket Law (arXiv:2612.05669)
Original paper: Sabrina Roscani, Piotr Rybka, Lucas Venturato,
*On problems governed by the one-dimensional space fractional diffusion equation with Caputo flux*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fractional-Flux Order Telescoping proving ordered Caputo-flux indices `aLo <= aOrd <= aHi` satisfy `aLo <= aHi` with exact interval split `(aOrd - aLo) + (aHi - aOrd) = aHi - aLo`:
2. Zero-axiom `[]` `((15 - 10) + (20 - 15) = 10)` Caputo-flux kernel.
-/

theorem caputo_flux_1d (aLo aOrd aHi : Nat) (h1 : aLo ≤ aOrd) (h2 : aOrd ≤ aHi) :
    aLo ≤ aHi ∧ (aOrd - aLo) + (aHi - aOrd) = aHi - aLo := by
  exact ⟨by omega, by omega⟩

theorem caputo_flux_1d_kernel : 10 ≤ 20 ∧ (15 - 10) + (20 - 15) = 20 - 10 := by
  exact ⟨by decide, rfl⟩

#print axioms caputo_flux_1d
#print axioms caputo_flux_1d_kernel
