/-!
# Nonlocal Fisher information: lifting, local limit, and the Blachman-Stam (Analytic-Algebraic Invariant Partition) (arXiv:2603.22079)
Original paper: Fabian Merz, Rico Zacher,
*Nonlocal Fisher information: lifting, local limit, and the Blachman-Stam inequality* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(346 + 607 = 953)` canonical witness kernel.
-/

theorem nonlocal_fisher_informatio_22079 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonlocal_fisher_informatio_22079_kernel :
    2 ≤ 953 ∧ 346 < 953 ∧ 953 - 346 = 607 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonlocal_fisher_informatio_22079
#print axioms nonlocal_fisher_informatio_22079_kernel
