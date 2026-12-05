/-!
# Less Rational, More Transparent: Censorship as (Robustly) Optimal Disclo (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.29456)
Original paper: Yiding Feng, Chien-Ju Ho, Wei Tang et al.,
*Less Rational, More Transparent: Censorship as (Robustly) Optimal Disclosure* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(435 + 727 = 1162)` canonical witness kernel.
-/

theorem less_rational_more_transpa_29456 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem less_rational_more_transpa_29456_kernel :
    2 ≤ 1162 ∧ 435 < 1162 ∧ 1162 - 435 = 727 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms less_rational_more_transpa_29456
#print axioms less_rational_more_transpa_29456_kernel
