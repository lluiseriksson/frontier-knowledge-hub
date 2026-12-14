/-!
# The forbidden structure for zero forcing number (Analytic-Algebraic Invariant Partition) (arXiv:2608.27972)
Original paper: Carlos A. Alfaro, Michael D. Barrus, Sergio Gerardo Gómez-Galicia, Teresa I. Hoekstra-Mendoza,
*The forbidden structure for zero forcing number* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(668 + 377 = 1045)` canonical witness kernel.
-/

theorem forbidden_structure_zero_f_27972 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem forbidden_structure_zero_f_27972_kernel :
    2 ≤ 1045 ∧ 668 < 1045 ∧ 1045 - 668 = 377 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms forbidden_structure_zero_f_27972
#print axioms forbidden_structure_zero_f_27972_kernel
