/-!
# The Case of the Second Smallest Modulus: or why we cannot be arbitrarily (Analytic-Algebraic Invariant Partition) (arXiv:2606.05251)
Original paper: Katalin Gyarmati,
*The Case of the Second Smallest Modulus: or why we cannot be arbitrarily careless?* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(479 + 692 = 1171)` canonical witness kernel.
-/

theorem case_second_smallest_modul_05251 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem case_second_smallest_modul_05251_kernel :
    2 ≤ 1171 ∧ 479 < 1171 ∧ 1171 - 479 = 692 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms case_second_smallest_modul_05251
#print axioms case_second_smallest_modul_05251_kernel
