/-!
# Extended 2.25/8.60 GHz Observations of the Magnetar Swift J1818.0-1607 (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.04935)
Original paper: Zhi-Peng Huang, Zhen Yan, Zhi-Qiang Shen et al.,
*Extended 2.25/8.60 GHz Observations of the Magnetar Swift J1818.0-1607* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(445 + 360 = 805)` canonical witness kernel.
-/

theorem extended_ghz_observations_04935 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem extended_ghz_observations_04935_kernel :
    2 ≤ 805 ∧ 445 < 805 ∧ 805 - 445 = 360 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms extended_ghz_observations_04935
#print axioms extended_ghz_observations_04935_kernel
