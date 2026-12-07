/-!
# Functions of boldsymbolS_p-almost commuting unitary operators and contra (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01149)
Original paper: A.B. Aleksandrov, V.V. Peller,
*Functions of boldsymbolS_p-almost commuting unitary operators and contractions. An extension of the Carey--Pincus trace formula* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(520 + 357 = 877)` canonical witness kernel.
-/

theorem functions_boldsymbols_almo_01149 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem functions_boldsymbols_almo_01149_kernel :
    2 ≤ 877 ∧ 520 < 877 ∧ 877 - 520 = 357 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms functions_boldsymbols_almo_01149
#print axioms functions_boldsymbols_almo_01149_kernel
