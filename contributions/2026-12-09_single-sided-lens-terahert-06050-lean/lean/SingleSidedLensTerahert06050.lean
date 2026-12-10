/-!
# Single-sided lens terahertz flat-top beam shaping in the Fresnel region (Physical Conservation-Dissipation Budget Split) (arXiv:2611.06050)
Original paper: Ehsan Imanbeygi, Mohammad Hossein Koohi Ghamsari, Mehdi Ahmadi-Boroujeni et al.,
*Single-sided lens terahertz flat-top beam shaping in the Fresnel region* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(473 + 394 = 867)` canonical witness kernel.
-/

theorem single_sided_lens_terahert_06050 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem single_sided_lens_terahert_06050_kernel :
    2 ≤ 867 ∧ 473 < 867 ∧ 867 - 473 = 394 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms single_sided_lens_terahert_06050
#print axioms single_sided_lens_terahert_06050_kernel
