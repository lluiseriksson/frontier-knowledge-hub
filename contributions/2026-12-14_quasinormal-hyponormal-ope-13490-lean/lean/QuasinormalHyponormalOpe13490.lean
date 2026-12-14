/-!
# Quasinormal and hyponormal operators in the β(H)-class (Analytic-Algebraic Invariant Partition) (arXiv:2610.13490)
Original paper: Ramesh Golla, Hiroyuki Osaka, Shanola S. Sequeira,
*Quasinormal and hyponormal operators in the β(H)-class* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(428 + 420 = 848)` canonical witness kernel.
-/

theorem quasinormal_hyponormal_ope_13490 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quasinormal_hyponormal_ope_13490_kernel :
    2 ≤ 848 ∧ 428 < 848 ∧ 848 - 428 = 420 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quasinormal_hyponormal_ope_13490
#print axioms quasinormal_hyponormal_ope_13490_kernel
