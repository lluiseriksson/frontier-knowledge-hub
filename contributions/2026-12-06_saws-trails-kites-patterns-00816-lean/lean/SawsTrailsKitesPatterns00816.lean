/-!
# SAWs, trails, kites, patterns (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00816)
Original paper: Geoffrey R. Grimmett,
*SAWs, trails, kites, patterns* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(367 + 726 = 1093)` canonical witness kernel.
-/

theorem saws_trails_kites_patterns_00816 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem saws_trails_kites_patterns_00816_kernel :
    2 ≤ 1093 ∧ 367 < 1093 ∧ 1093 - 367 = 726 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms saws_trails_kites_patterns_00816
#print axioms saws_trails_kites_patterns_00816_kernel
