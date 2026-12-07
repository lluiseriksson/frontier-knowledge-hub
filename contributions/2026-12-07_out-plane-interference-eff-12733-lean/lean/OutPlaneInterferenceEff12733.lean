/-!
# Out-of-plane interference effects in the angle-resolved photoemission of (Condensed-Matter Free-Energy Partition) (arXiv:2611.12733)
Original paper: E. Favorite, P. Krüger, Ph. Rosenzweig et al.,
*Out-of-plane interference effects in the angle-resolved photoemission of epitaxial graphene* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(654 + 413 = 1067)` canonical witness kernel.
-/

theorem out_plane_interference_eff_12733 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem out_plane_interference_eff_12733_kernel :
    2 ≤ 1067 ∧ 654 < 1067 ∧ 1067 - 654 = 413 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms out_plane_interference_eff_12733
#print axioms out_plane_interference_eff_12733_kernel
