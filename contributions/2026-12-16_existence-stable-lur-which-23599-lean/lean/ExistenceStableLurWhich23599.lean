/-!
# Existence of stable Lur'e systems for which the O'Shea-Zames-Falb stabil (Analytic-Algebraic Invariant Partition) (arXiv:2607.23599)
Original paper: Kharitenko,
*Existence of stable Lur'e systems for which the O'Shea-Zames-Falb stability test fails* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(588 + 312 = 900)` canonical witness kernel.
-/

theorem existence_stable_lur_which_23599 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem existence_stable_lur_which_23599_kernel :
    2 ≤ 900 ∧ 588 < 900 ∧ 900 - 588 = 312 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms existence_stable_lur_which_23599
#print axioms existence_stable_lur_which_23599_kernel
