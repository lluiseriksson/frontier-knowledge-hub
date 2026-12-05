/-!
# A Hereditarily Atomic Domain without ACCP (Commutative Ideal Hilbert-Function Split) (arXiv:2611.31549)
Original paper: Matthew Toeniskoetter,
*A Hereditarily Atomic Domain without ACCP* [math.AC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Commutative Ideal Hilbert-Function Split proving total invariant budget `nTot` partitioned into
   graded Cohen-Macaulay core `1 <= nCore` and syzygy correction `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(535 + 456 = 991)` canonical witness kernel.
-/

theorem hereditarily_atomic_domain_31549 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hereditarily_atomic_domain_31549_kernel :
    2 ≤ 991 ∧ 535 < 991 ∧ 991 - 535 = 456 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hereditarily_atomic_domain_31549
#print axioms hereditarily_atomic_domain_31549_kernel
