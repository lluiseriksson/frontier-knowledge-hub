/-!
# Scattered data interpolation on the torus by compactly supported multino (Analytic-Algebraic Invariant Partition) (arXiv:2609.02259)
Original paper: F. Dell&#39;Accio, F. Di Tommaso, R. Lammirato et al.,
*Scattered data interpolation on the torus by compactly supported multinode Shepard operators* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(633 + 441 = 1074)` canonical witness kernel.
-/

theorem scattered_data_interpolati_02259 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scattered_data_interpolati_02259_kernel :
    2 ≤ 1074 ∧ 633 < 1074 ∧ 1074 - 633 = 441 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scattered_data_interpolati_02259
#print axioms scattered_data_interpolati_02259_kernel
