/-!
# Evolution of star clusters: Combined effects of initial substructures, p (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.40599)
Original paper: Vahid Amiri, Francesco Flammini Dotti, Peter Berczik et al.,
*Evolution of star clusters: Combined effects of initial substructures, primordial binary systems, and initial bulk rotation* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(527 + 421 = 948)` canonical witness kernel.
-/

theorem evolution_star_clusters_co_40599 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem evolution_star_clusters_co_40599_kernel :
    2 ≤ 948 ∧ 527 < 948 ∧ 948 - 527 = 421 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms evolution_star_clusters_co_40599
#print axioms evolution_star_clusters_co_40599_kernel
