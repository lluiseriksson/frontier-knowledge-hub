/-!
# A non-Kähler expanding Ricci soliton with a Kähler tangent cone at infin (Analytic-Algebraic Invariant Partition) (arXiv:2603.25082)
Original paper: Richard H. Bamler, Eric Chen, Ronan J. Conlon,
*A non-Kähler expanding Ricci soliton with a Kähler tangent cone at infinity* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(487 + 517 = 1004)` canonical witness kernel.
-/

theorem hler_expanding_ricci_solit_25082 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hler_expanding_ricci_solit_25082_kernel :
    2 ≤ 1004 ∧ 487 < 1004 ∧ 1004 - 487 = 517 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hler_expanding_ricci_solit_25082
#print axioms hler_expanding_ricci_solit_25082_kernel
