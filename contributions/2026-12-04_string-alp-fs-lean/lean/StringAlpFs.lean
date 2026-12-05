/-!
# Cosmic-String Free-Streaming ALP Dark-Radiation Delta-N_eff Additive Bound (arXiv:2611.37611)
Original paper: Riccardo Impavido, Nicola Barbieri, Luca Caloni et al.,
*Cosmological Bounds on Free-Streaming Axion-like Particles from Cosmic Strings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Relativistic-Species Shift proving adding positive cosmic-string ALP radiation `1 <= dN` to Standard Model neutrino count `nSm` (`nSm + dN = nTot`) strictly increases total `N_eff` (`nSm < nTot`) with `nTot - nSm = dN`.
2. Zero-axiom `[]` `(3044 SM + 250 ALP = 3294 milli-N_eff)` cosmic-string ALP kernel.
-/

theorem string_alp_fs (nSm dN nTot : Nat) (hd : 1 ≤ dN) (hSum : nSm + dN = nTot) :
    nSm < nTot ∧ nTot - nSm = dN := by
  exact ⟨by omega, by omega⟩

theorem string_alp_fs_kernel :
    3044 < 3294 ∧ 3294 - 3044 = 250 := by
  exact ⟨by decide, rfl⟩

#print axioms string_alp_fs
#print axioms string_alp_fs_kernel
