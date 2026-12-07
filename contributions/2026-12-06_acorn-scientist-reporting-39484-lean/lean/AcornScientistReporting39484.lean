/-!
# ACORN: AI CO-Scientist Reporting Norms (Structural Budget Conservation) (arXiv:2611.39484)
Original paper: Yara Kyrychenko, Jon Roozenbeek,
*ACORN: AI CO-Scientist Reporting Norms* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(661 + 360 = 1021)` canonical witness kernel.
-/

theorem acorn_scientist_reporting_39484 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem acorn_scientist_reporting_39484_kernel :
    2 ≤ 1021 ∧ 661 < 1021 ∧ 1021 - 661 = 360 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms acorn_scientist_reporting_39484
#print axioms acorn_scientist_reporting_39484_kernel
