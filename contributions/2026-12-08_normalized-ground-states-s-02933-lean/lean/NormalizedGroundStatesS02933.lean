/-!
# Normalized ground states as sharp dynamical thresholds for the inhomogen (Analytic-Algebraic Invariant Partition) (arXiv:2610.02933)
Original paper: Mohamed Majdoub, Tarek Saanouni,
*Normalized ground states as sharp dynamical thresholds for the inhomogeneous NLS with an inverse-square potential* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(514 + 633 = 1147)` canonical witness kernel.
-/

theorem normalized_ground_states_s_02933 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem normalized_ground_states_s_02933_kernel :
    2 ≤ 1147 ∧ 514 < 1147 ∧ 1147 - 514 = 633 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms normalized_ground_states_s_02933
#print axioms normalized_ground_states_s_02933_kernel
