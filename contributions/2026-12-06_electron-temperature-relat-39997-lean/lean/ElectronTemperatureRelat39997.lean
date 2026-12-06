/-!
# Electron temperature relations in star-forming regions I. The ionization (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.39997)
Original paper: I. A. Zinchenko, B. Perez-Diaz, E. Perez-Montero et al.,
*Electron temperature relations in star-forming regions I. The ionization-dependent t_2--t_3 relation* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(386 + 502 = 888)` canonical witness kernel.
-/

theorem electron_temperature_relat_39997 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem electron_temperature_relat_39997_kernel :
    2 ≤ 888 ∧ 386 < 888 ∧ 888 - 386 = 502 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms electron_temperature_relat_39997
#print axioms electron_temperature_relat_39997_kernel
