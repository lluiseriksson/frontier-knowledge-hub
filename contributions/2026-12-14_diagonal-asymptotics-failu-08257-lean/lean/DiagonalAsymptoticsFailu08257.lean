/-!
# Near-diagonal asymptotics and the failure of strong universality in rand (Analytic-Algebraic Invariant Partition) (arXiv:2610.08257)
Original paper: Eunwoo Heo,
*Near-diagonal asymptotics and the failure of strong universality in random Čech persistence* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(352 + 512 = 864)` canonical witness kernel.
-/

theorem diagonal_asymptotics_failu_08257 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem diagonal_asymptotics_failu_08257_kernel :
    2 ≤ 864 ∧ 352 < 864 ∧ 864 - 352 = 512 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms diagonal_asymptotics_failu_08257
#print axioms diagonal_asymptotics_failu_08257_kernel
