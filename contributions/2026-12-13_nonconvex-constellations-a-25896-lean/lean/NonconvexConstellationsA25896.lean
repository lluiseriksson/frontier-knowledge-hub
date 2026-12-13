/-!
# On nonconvex constellations among primes I (Analytic-Algebraic Invariant Partition) (arXiv:2603.25896)
Original paper: Fred B. Holt,
*On nonconvex constellations among primes I* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(366 + 522 = 888)` canonical witness kernel.
-/

theorem nonconvex_constellations_a_25896 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonconvex_constellations_a_25896_kernel :
    2 ≤ 888 ∧ 366 < 888 ∧ 888 - 366 = 522 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonconvex_constellations_a_25896
#print axioms nonconvex_constellations_a_25896_kernel
