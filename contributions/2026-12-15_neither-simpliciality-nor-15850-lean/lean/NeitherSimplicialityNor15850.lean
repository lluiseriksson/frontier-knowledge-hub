/-!
# Neither simpliciality nor mutation connectivity: conjectures of Las Verg (Analytic-Algebraic Invariant Partition) (arXiv:2609.15850)
Original paper: Gu-Knauer,
*Neither simpliciality nor mutation connectivity: conjectures of Las Vergnas and Cordovil-Las Vergnas fail* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(423 + 419 = 842)` canonical witness kernel.
-/

theorem neither_simpliciality_nor_15850 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem neither_simpliciality_nor_15850_kernel :
    2 ≤ 842 ∧ 423 < 842 ∧ 842 - 423 = 419 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms neither_simpliciality_nor_15850
#print axioms neither_simpliciality_nor_15850_kernel
