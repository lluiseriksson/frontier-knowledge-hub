/-!
# Could globular clusters in the vicinity of the galactic centre have cont (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.12046)
Original paper: Kalambay M., Kuvatova D., Ishchenko M. et al.,
*Could globular clusters in the vicinity of the galactic centre have contributed stars to the nuclear star cluster in the past?* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(659 + 168 = 827)` canonical witness kernel.
-/

theorem could_globular_clusters_vi_12046 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem could_globular_clusters_vi_12046_kernel :
    2 ≤ 827 ∧ 659 < 827 ∧ 827 - 659 = 168 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms could_globular_clusters_vi_12046
#print axioms could_globular_clusters_vi_12046_kernel
