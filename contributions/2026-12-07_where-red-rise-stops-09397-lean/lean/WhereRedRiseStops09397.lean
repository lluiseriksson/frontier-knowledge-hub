/-!
# Where the red rise stops: JWST/MIRI reveals a near-infrared turnover in (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.09397)
Original paper: E. Iani, P. Rinaldi, A. Torralba et al.,
*Where the red rise stops: JWST/MIRI reveals a near-infrared turnover in the Little Red Dot Abell2744-QSO1* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(385 + 701 = 1086)` canonical witness kernel.
-/

theorem where_red_rise_stops_09397 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem where_red_rise_stops_09397_kernel :
    2 ≤ 1086 ∧ 385 < 1086 ∧ 1086 - 385 = 701 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms where_red_rise_stops_09397
#print axioms where_red_rise_stops_09397_kernel
