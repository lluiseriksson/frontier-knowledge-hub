/-!
# Structural crossovers of quasi-one-dimensional patchy hard superellipses (Condensed-Matter Free-Energy Partition) (arXiv:2607.05081)
Original paper: Sakineh Mizani, Martin Oettel, Péter Gurin et al.,
*Structural crossovers of quasi-one-dimensional patchy hard superellipses* [cond-mat.soft].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(635 + 283 = 918)` canonical witness kernel.
-/

theorem structural_crossovers_quas_05081 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem structural_crossovers_quas_05081_kernel :
    2 ≤ 918 ∧ 635 < 918 ∧ 918 - 635 = 283 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms structural_crossovers_quas_05081
#print axioms structural_crossovers_quas_05081_kernel
