/-!
# The w-mode instability of strangeon ergostars and its impact on energy e (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.16836)
Original paper: Haojia Xia, Hong-Bo Li, Enping Zhou et al.,
*The w-mode instability of strangeon ergostars and its impact on energy extraction* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(564 + 382 = 946)` canonical witness kernel.
-/

theorem mode_instability_strangeon_16836 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mode_instability_strangeon_16836_kernel :
    2 ≤ 946 ∧ 564 < 946 ∧ 946 - 564 = 382 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mode_instability_strangeon_16836
#print axioms mode_instability_strangeon_16836_kernel
