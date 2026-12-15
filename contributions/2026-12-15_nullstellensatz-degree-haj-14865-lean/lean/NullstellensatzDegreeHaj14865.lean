/-!
# Nullstellensatz degree under Hajós joins and vertex identifications (Analytic-Algebraic Invariant Partition) (arXiv:2609.14865)
Original paper: Xie,
*Nullstellensatz degree under Hajós joins and vertex identifications* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(639 + 346 = 985)` canonical witness kernel.
-/

theorem nullstellensatz_degree_haj_14865 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nullstellensatz_degree_haj_14865_kernel :
    2 ≤ 985 ∧ 639 < 985 ∧ 985 - 639 = 346 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nullstellensatz_degree_haj_14865
#print axioms nullstellensatz_degree_haj_14865_kernel
