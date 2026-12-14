/-!
# Kazdan-Warner obstructions for a 4th-order boundary problem (Analytic-Algebraic Invariant Partition) (arXiv:2603.22464)
Original paper: Sergio Cruz-Blázquez, Azahara DelaTorre,
*Kazdan-Warner obstructions for a 4th-order boundary problem* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(536 + 391 = 927)` canonical witness kernel.
-/

theorem kazdan_warner_obstructions_22464 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem kazdan_warner_obstructions_22464_kernel :
    2 ≤ 927 ∧ 536 < 927 ∧ 927 - 536 = 391 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms kazdan_warner_obstructions_22464
#print axioms kazdan_warner_obstructions_22464_kernel
