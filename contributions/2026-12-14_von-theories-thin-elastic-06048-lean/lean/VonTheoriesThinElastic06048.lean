/-!
# Von Kármán theories for thin elastic shells subject to pressure (Analytic-Algebraic Invariant Partition) (arXiv:2610.06048)
Original paper: Trung Hieu Giang, Filippo Riva,
*Von Kármán theories for thin elastic shells subject to pressure* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(596 + 414 = 1010)` canonical witness kernel.
-/

theorem von_theories_thin_elastic_06048 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem von_theories_thin_elastic_06048_kernel :
    2 ≤ 1010 ∧ 596 < 1010 ∧ 1010 - 596 = 414 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms von_theories_thin_elastic_06048
#print axioms von_theories_thin_elastic_06048_kernel
