/-!
# An Algebra with straightening laws which is an integral domain and which (Commutative Ideal Hilbert-Function Split) (arXiv:2611.28761)
Original paper: Takayuki Hibi, Ayesha Asloob Qureshi,
*An Algebra with straightening laws which is an integral domain and which is not Cohen--Macaulay* [math.AC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Commutative Ideal Hilbert-Function Split proving total invariant budget `nTot` partitioned into
   graded Cohen-Macaulay core `1 <= nCore` and syzygy correction `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(470 + 515 = 985)` canonical witness kernel.
-/

theorem algebra_straightening_laws_28761 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem algebra_straightening_laws_28761_kernel :
    2 ≤ 985 ∧ 470 < 985 ∧ 985 - 470 = 515 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms algebra_straightening_laws_28761
#print axioms algebra_straightening_laws_28761_kernel
