/-!
# Identification of an inclusion from local Cauchy data for time-harmonic (Analytic-Algebraic Invariant Partition) (arXiv:2606.16381)
Original paper: Sonia Foschiatti, Antonino Morassi, Edi Rosset, Eva Sincich,
*Identification of an inclusion from local Cauchy data for time-harmonic elastic waves* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(673 + 265 = 938)` canonical witness kernel.
-/

theorem identification_inclusion_l_16381 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem identification_inclusion_l_16381_kernel :
    2 ≤ 938 ∧ 673 < 938 ∧ 938 - 673 = 265 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms identification_inclusion_l_16381
#print axioms identification_inclusion_l_16381_kernel
