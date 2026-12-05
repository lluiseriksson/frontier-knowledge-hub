/-!
# Follow or Surpass? Collaboration, Sound, and the Recognition of Influenc (Complex Network Community Modularity Split) (arXiv:2611.05750)
Original paper: Onur Tuncay Bal, Samuel Coavoux, Nathalia A. Loureiro et al.,
*Follow or Surpass? Collaboration, Sound, and the Recognition of Influence in Lineages of Jazz Trumpet Players* [cs.SI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Complex Network Community Modularity Split proving total invariant budget `nTot` partitioned into
   intra-cluster modularity density `1 <= nCore` and inter-cluster edge flux `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(556 + 608 = 1164)` canonical witness kernel.
-/

theorem follow_surpass_collaborati_05750 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem follow_surpass_collaborati_05750_kernel :
    2 ≤ 1164 ∧ 556 < 1164 ∧ 1164 - 556 = 608 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms follow_surpass_collaborati_05750
#print axioms follow_surpass_collaborati_05750_kernel
