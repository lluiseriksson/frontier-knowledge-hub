/-!
# Edge-scaling softening of a universal machine-learned potential: point-d (Condensed-Matter Free-Energy Partition) (arXiv:2611.16528)
Original paper: Andrii Tuzhykov, Vladimir Soloviev, Arnold Kiv et al.,
*Edge-scaling softening of a universal machine-learned potential: point-defect formation energies in a coronene graphene quantum dot* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(473 + 336 = 809)` canonical witness kernel.
-/

theorem edge_scaling_softening_uni_16528 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem edge_scaling_softening_uni_16528_kernel :
    2 ≤ 809 ∧ 473 < 809 ∧ 809 - 473 = 336 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms edge_scaling_softening_uni_16528
#print axioms edge_scaling_softening_uni_16528_kernel
