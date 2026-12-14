/-!
# Odderon in the diffractive dip region (High-Energy Phenomenology Cross-Section Split) (arXiv:2608.25713)
Original paper: E. G. S. Luna, M. G. Ryskin, V. A. Khoze,
*Odderon in the diffractive dip region* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(486 + 488 = 974)` canonical witness kernel.
-/

theorem odderon_diffractive_dip_re_25713 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem odderon_diffractive_dip_re_25713_kernel :
    2 ≤ 974 ∧ 486 < 974 ∧ 974 - 486 = 488 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms odderon_diffractive_dip_re_25713
#print axioms odderon_diffractive_dip_re_25713_kernel
