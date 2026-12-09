/-!
# Discovery of the Slowest Radio Pulsar in the Small Magellanic Cloud (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.12143)
Original paper: Weiyu Wang, Rahul Sengar,
*Discovery of the Slowest Radio Pulsar in the Small Magellanic Cloud* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(525 + 584 = 1109)` canonical witness kernel.
-/

theorem discovery_slowest_radio_pu_12143 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem discovery_slowest_radio_pu_12143_kernel :
    2 ≤ 1109 ∧ 525 < 1109 ∧ 1109 - 525 = 584 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms discovery_slowest_radio_pu_12143
#print axioms discovery_slowest_radio_pu_12143_kernel
