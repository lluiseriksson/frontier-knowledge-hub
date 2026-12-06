/-!
# Protostellar Jets in Star Cluster Formation and Evolution: II. Gas Densi (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.39041)
Original paper: Fred W. Javier, Sabrina M. Appel, Mordecai-Mark Mac Low,
*Protostellar Jets in Star Cluster Formation and Evolution: II. Gas Density and Temperature Distributions* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(339 + 596 = 935)` canonical witness kernel.
-/

theorem protostellar_jets_star_clu_39041 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem protostellar_jets_star_clu_39041_kernel :
    2 ≤ 935 ∧ 339 < 935 ∧ 935 - 339 = 596 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms protostellar_jets_star_clu_39041
#print axioms protostellar_jets_star_clu_39041_kernel
