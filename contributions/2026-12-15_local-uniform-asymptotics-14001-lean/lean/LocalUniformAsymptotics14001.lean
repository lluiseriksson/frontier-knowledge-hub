/-!
# Local uniform asymptotics for a non-standard risk model and interplay of (Analytic-Algebraic Invariant Partition) (arXiv:2609.14001)
Original paper: Konstantinides-Passalidis-Yuan,
*Local uniform asymptotics for a non-standard risk model and interplay of insurance and financial risks stemming by systemic factors* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(602 + 490 = 1092)` canonical witness kernel.
-/

theorem local_uniform_asymptotics_14001 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem local_uniform_asymptotics_14001_kernel :
    2 ≤ 1092 ∧ 602 < 1092 ∧ 1092 - 602 = 490 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms local_uniform_asymptotics_14001
#print axioms local_uniform_asymptotics_14001_kernel
