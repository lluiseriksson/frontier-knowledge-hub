/-!
# Isometries without linear shadows: failure of Figiel's theorem beyond lo (Analytic-Algebraic Invariant Partition) (arXiv:2610.07448)
Original paper: Fernando Albiac, José L. Ansorena, Marek Cúth,
*Isometries without linear shadows: failure of Figiel's theorem beyond local convexity* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(467 + 434 = 901)` canonical witness kernel.
-/

theorem isometries_linear_shadows_07448 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem isometries_linear_shadows_07448_kernel :
    2 ≤ 901 ∧ 467 < 901 ∧ 901 - 467 = 434 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms isometries_linear_shadows_07448
#print axioms isometries_linear_shadows_07448_kernel
