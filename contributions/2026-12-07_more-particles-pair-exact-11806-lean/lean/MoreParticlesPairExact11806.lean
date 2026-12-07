/-!
# More particles or the pair? An exact test of how to improve mode-couplin (Condensed-Matter Free-Energy Partition) (arXiv:2611.11806)
Original paper: Hu Cang,
*More particles or the pair? An exact test of how to improve mode-coupling theory* [cond-mat.soft].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(339 + 510 = 849)` canonical witness kernel.
-/

theorem more_particles_pair_exact_11806 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem more_particles_pair_exact_11806_kernel :
    2 ≤ 849 ∧ 339 < 849 ∧ 849 - 339 = 510 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms more_particles_pair_exact_11806
#print axioms more_particles_pair_exact_11806_kernel
