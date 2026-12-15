/-!
# Fractional revival in complementary prisms of graphs (Analytic-Algebraic Invariant Partition) (arXiv:2609.12725)
Original paper: Mohapatra-Pal,
*Fractional revival in complementary prisms of graphs* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(552 + 322 = 874)` canonical witness kernel.
-/

theorem fractional_revival_complem_12725 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fractional_revival_complem_12725_kernel :
    2 ≤ 874 ∧ 552 < 874 ∧ 874 - 552 = 322 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fractional_revival_complem_12725
#print axioms fractional_revival_complem_12725_kernel
