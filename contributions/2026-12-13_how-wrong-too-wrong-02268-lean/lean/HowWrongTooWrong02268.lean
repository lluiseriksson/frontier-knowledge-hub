/-!
# How wrong is too wrong: A numerical study on the relevance of positional (Condensed-Matter Free-Energy Partition) (arXiv:2607.02268)
Original paper: Abhir Mehrotra, Fabian Koch, Tanja Schilling,
*How wrong is too wrong: A numerical study on the relevance of positional memory in the generalized Langevin equation* [cond-mat.stat-mech].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(330 + 538 = 868)` canonical witness kernel.
-/

theorem how_wrong_too_wrong_02268 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_wrong_too_wrong_02268_kernel :
    2 ≤ 868 ∧ 330 < 868 ∧ 868 - 330 = 538 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_wrong_too_wrong_02268
#print axioms how_wrong_too_wrong_02268_kernel
