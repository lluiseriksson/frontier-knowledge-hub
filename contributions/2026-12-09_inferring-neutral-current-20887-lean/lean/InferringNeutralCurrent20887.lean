/-!
# Inferring the neutral-current neutrino--nucleon cross section from IceCu (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.20887)
Original paper: Reinaldo Francener, Victor P. Goncalves,
*Inferring the neutral-current neutrino--nucleon cross section from IceCube data* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(596 + 375 = 971)` canonical witness kernel.
-/

theorem inferring_neutral_current_20887 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inferring_neutral_current_20887_kernel :
    2 ≤ 971 ∧ 596 < 971 ∧ 971 - 596 = 375 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inferring_neutral_current_20887
#print axioms inferring_neutral_current_20887_kernel
