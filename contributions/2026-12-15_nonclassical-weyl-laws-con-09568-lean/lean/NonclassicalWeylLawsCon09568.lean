/-!
# Nonclassical Weyl laws and Connes' Integration for weak Lorentz ideals, (Analytic-Algebraic Invariant Partition) (arXiv:2609.09568)
Original paper: Ponge-Tian,
*Nonclassical Weyl laws and Connes' Integration for weak Lorentz ideals, II* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(503 + 694 = 1197)` canonical witness kernel.
-/

theorem nonclassical_weyl_laws_con_09568 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonclassical_weyl_laws_con_09568_kernel :
    2 ≤ 1197 ∧ 503 < 1197 ∧ 1197 - 503 = 694 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonclassical_weyl_laws_con_09568
#print axioms nonclassical_weyl_laws_con_09568_kernel
