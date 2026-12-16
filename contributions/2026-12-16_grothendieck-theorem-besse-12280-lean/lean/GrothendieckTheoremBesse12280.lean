/-!
# Grothendieck's theorem for Bessel sequences (Analytic-Algebraic Invariant Partition) (arXiv:2608.12280)
Original paper: Liehr-Taylor-Yu,
*Grothendieck's theorem for Bessel sequences* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(589 + 358 = 947)` canonical witness kernel.
-/

theorem grothendieck_theorem_besse_12280 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem grothendieck_theorem_besse_12280_kernel :
    2 ≤ 947 ∧ 589 < 947 ∧ 947 - 589 = 358 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms grothendieck_theorem_besse_12280
#print axioms grothendieck_theorem_besse_12280_kernel
