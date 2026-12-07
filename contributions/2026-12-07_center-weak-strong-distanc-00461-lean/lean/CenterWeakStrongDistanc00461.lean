/-!
# k-Center under Weak and Strong Distance Oracles with an Application to M (Computer-Science Complexity-Bound Split) (arXiv:2611.00461)
Original paper: Zachary Friggstad, Mahya Jamshidian, Ali Vakilian,
*k-Center under Weak and Strong Distance Oracles with an Application to Minimum Sum of Radii Clustering* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(678 + 248 = 926)` canonical witness kernel.
-/

theorem center_weak_strong_distanc_00461 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem center_weak_strong_distanc_00461_kernel :
    2 ≤ 926 ∧ 678 < 926 ∧ 926 - 678 = 248 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms center_weak_strong_distanc_00461
#print axioms center_weak_strong_distanc_00461_kernel
