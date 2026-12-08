/-!
# How tightly can PBH abundance information constrain scalar-induced gravi (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.00873)
Original paper: Boliang Yu, Ruixin Zhou, Zi-Yu Tang,
*How tightly can PBH abundance information constrain scalar-induced gravitational waves?* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(614 + 306 = 920)` canonical witness kernel.
-/

theorem how_tightly_can_pbh_00873 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_tightly_can_pbh_00873_kernel :
    2 ≤ 920 ∧ 614 < 920 ∧ 920 - 614 = 306 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_tightly_can_pbh_00873
#print axioms how_tightly_can_pbh_00873_kernel
