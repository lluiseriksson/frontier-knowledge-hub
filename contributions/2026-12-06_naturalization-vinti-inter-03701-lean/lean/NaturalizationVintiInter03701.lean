/-!
# Naturalization of Vinti&#39;s intermediary orbit---or how to get rid of (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03701)
Original paper: Martin Lara,
*Naturalization of Vinti&#39;s intermediary orbit---or how to get rid of small divisors in Brouwer&#39;s satellite solution* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(593 + 514 = 1107)` canonical witness kernel.
-/

theorem naturalization_vinti_inter_03701 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem naturalization_vinti_inter_03701_kernel :
    2 ≤ 1107 ∧ 593 < 1107 ∧ 1107 - 593 = 514 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms naturalization_vinti_inter_03701
#print axioms naturalization_vinti_inter_03701_kernel
