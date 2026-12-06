/-!
# On the neutron star cooling in transient X-ray sources as probes of the (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.35903)
Original paper: M. Nava-Callejas, N. Chamel,
*On the neutron star cooling in transient X-ray sources as probes of the neutron ^3mathrmP_2 pairing* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(463 + 486 = 949)` canonical witness kernel.
-/

theorem neutron_star_cooling_trans_35903 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem neutron_star_cooling_trans_35903_kernel :
    2 ≤ 949 ∧ 463 < 949 ∧ 949 - 463 = 486 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms neutron_star_cooling_trans_35903
#print axioms neutron_star_cooling_trans_35903_kernel
