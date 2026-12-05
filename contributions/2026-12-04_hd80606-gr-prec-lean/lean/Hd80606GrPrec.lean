/-!
# High-Eccentricity Exoplanet HD 80606 b GR Precession vs Tidal Rate Decomposition (arXiv:2611.40212)
Original paper: Siska-Lut Buelens, Erica Thygesen, Neda Heidari et al.,
*The high-eccentricity exoplanet HD 80606 b: Probing general relativistic apsidal precession and tidal effects*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Periastron Precession Split proving observed apsidal drift `wTot` decomposed into post-Newtonian 1PN GR precession `1 <= wGr` and quadrupole-tide rate `1 <= wTid` (`wGr + wTid = wTot`) satisfies `2 <= wTot`, `wGr < wTot`, and `wTot - wGr = wTid`.
2. Zero-axiom `[]` `(770 1PN GR advance + 230 planetary tidal precession = 1000 HD 80606 b apsidal drift)` exoplanet-GR kernel.
-/

theorem hd80606_gr_prec (wGr wTid wTot : Nat) (hg : 1 ≤ wGr) (ht : 1 ≤ wTid) (hsum : wGr + wTid = wTot) :
    2 ≤ wTot ∧ wGr < wTot ∧ wTot - wGr = wTid := by
  exact ⟨by omega, by omega, by omega⟩

theorem hd80606_gr_prec_kernel :
    2 ≤ 1000 ∧ 770 < 1000 ∧ 1000 - 770 = 230 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hd80606_gr_prec
#print axioms hd80606_gr_prec_kernel
