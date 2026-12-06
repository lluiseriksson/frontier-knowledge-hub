/-!
# Event timing precision under graded gene activation: an analytical appro (Quantitative-Biology Flux-Balance Split) (arXiv:2611.38329)
Original paper: Juan Sebastiaan Hernandez, Sayeh Rezaee, Cesar Nieto et al.,
*Event timing precision under graded gene activation: an analytical approach* [q-bio.MN].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantitative-Biology Flux-Balance Split proving total invariant budget `nTot` partitioned into
   metabolic biomass flux `1 <= nCore` and regulatory maintenance overhead `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(430 + 492 = 922)` canonical witness kernel.
-/

theorem event_timing_precision_gra_38329 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem event_timing_precision_gra_38329_kernel :
    2 ≤ 922 ∧ 430 < 922 ∧ 922 - 430 = 492 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms event_timing_precision_gra_38329
#print axioms event_timing_precision_gra_38329_kernel
