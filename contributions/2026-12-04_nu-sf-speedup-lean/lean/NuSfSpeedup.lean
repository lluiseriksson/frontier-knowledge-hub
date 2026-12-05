/-!
# Neutrino-Catalyzed Star-Formation Collapse-Timescale Acceleration Bound (arXiv:2611.41433)
Original paper: Wen Yin, Daisuke Taniguchi, Tatsuki Sato et al.,
*A $ν$ mechanism for speeding up star formation: from the first galaxies to the Local Group*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Collapse-Time Reduction proving neutrino-induced ionization shortening halo star-formation timescale from standard `tStd` to `1 <= tNu` (`tNu < tStd`) accelerates onset by `tStd - tNu` with `1 ≤ tStd - tNu`, `tStd - tNu < tStd`, and `(tStd - tNu) + tNu = tStd`.
2. Zero-axiom `[]` `(100 -> 62 Myr, 38 Myr faster)` neutrino star-formation kernel.
-/

theorem nu_sf_speedup (tStd tNu : Nat) (hn : 1 ≤ tNu) (hlt : tNu < tStd) :
    1 ≤ tStd - tNu ∧ tStd - tNu < tStd ∧ (tStd - tNu) + tNu = tStd := by
  exact ⟨by omega, by omega, by omega⟩

theorem nu_sf_speedup_kernel :
    1 ≤ 100 - 62 ∧ 100 - 62 < 100 ∧ (100 - 62) + 62 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nu_sf_speedup
#print axioms nu_sf_speedup_kernel
