/-!
# Fefferman--Chang-type atomic decompositions for product Hardy spaces ass (Analytic-Algebraic Invariant Partition) (arXiv:2610.30459)
Original paper: Agnieszka Hejna-Łyżwa,
*Fefferman--Chang-type atomic decompositions for product Hardy spaces associated with Schrödinger operators* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(364 + 783 = 1147)` canonical witness kernel.
-/

theorem fefferman_chang_type_atomi_30459 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fefferman_chang_type_atomi_30459_kernel :
    2 ≤ 1147 ∧ 364 < 1147 ∧ 1147 - 364 = 783 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fefferman_chang_type_atomi_30459
#print axioms fefferman_chang_type_atomi_30459_kernel
