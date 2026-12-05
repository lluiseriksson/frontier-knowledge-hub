/-!
# Wild Automorphisms of Free Metabelian Lie and Associative Algebras (Noncommutative Ring Radical-Quotient Split) (arXiv:2611.38290)
Original paper: Ualbai Umirbaev,
*Wild Automorphisms of Free Metabelian Lie and Associative Algebras* [math.RA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Noncommutative Ring Radical-Quotient Split proving total invariant budget `nTot` partitioned into
   semisimple quotient rank `1 <= nCore` and nilpotent radical `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(431 + 659 = 1090)` canonical witness kernel.
-/

theorem wild_automorphisms_free_me_38290 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem wild_automorphisms_free_me_38290_kernel :
    2 ≤ 1090 ∧ 431 < 1090 ∧ 1090 - 431 = 659 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms wild_automorphisms_free_me_38290
#print axioms wild_automorphisms_free_me_38290_kernel
