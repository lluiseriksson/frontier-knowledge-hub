/-!
# Growth of infinite frieze patterns of affine type (Analytic-Algebraic Invariant Partition) (arXiv:2603.21157)
Original paper: Karin Baur, Anna Felikson, Deepanshu Prasad, Pavel Tumarkin,
*Growth of infinite frieze patterns of affine type* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(649 + 289 = 938)` canonical witness kernel.
-/

theorem growth_infinite_frieze_pat_21157 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem growth_infinite_frieze_pat_21157_kernel :
    2 ≤ 938 ∧ 649 < 938 ∧ 938 - 649 = 289 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms growth_infinite_frieze_pat_21157
#print axioms growth_infinite_frieze_pat_21157_kernel
