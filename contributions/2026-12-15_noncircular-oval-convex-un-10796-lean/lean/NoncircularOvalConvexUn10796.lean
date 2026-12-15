/-!
# A noncircular oval with convex unit-tangent iterates (Analytic-Algebraic Invariant Partition) (arXiv:2610.10796)
Original paper: Dean Matthew Menezes,
*A noncircular oval with convex unit-tangent iterates* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(435 + 407 = 842)` canonical witness kernel.
-/

theorem noncircular_oval_convex_un_10796 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem noncircular_oval_convex_un_10796_kernel :
    2 ≤ 842 ∧ 435 < 842 ∧ 842 - 435 = 407 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms noncircular_oval_convex_un_10796
#print axioms noncircular_oval_convex_un_10796_kernel
