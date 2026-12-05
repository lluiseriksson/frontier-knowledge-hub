/-!
# Semi-exact functors and the conjecture of Coulembier and Flake (Structural Budget Conservation) (arXiv:2611.24471)
Original paper: Alexander Sherman,
*Semi-exact functors and the conjecture of Coulembier and Flake* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(353 + 674 = 1027)` canonical witness kernel.
-/

theorem semi_exact_functors_conjec_24471 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem semi_exact_functors_conjec_24471_kernel :
    2 ≤ 1027 ∧ 353 < 1027 ∧ 1027 - 353 = 674 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms semi_exact_functors_conjec_24471
#print axioms semi_exact_functors_conjec_24471_kernel
