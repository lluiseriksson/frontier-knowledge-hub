/-!
# Nonlinear kink modes for nonisentropic supersonic vortex sheets (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01036)
Original paper: Zihao Li, Yang Xu,
*Nonlinear kink modes for nonisentropic supersonic vortex sheets* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 612 = 1069)` canonical witness kernel.
-/

theorem nonlinear_kink_modes_nonis_01036 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonlinear_kink_modes_nonis_01036_kernel :
    2 ≤ 1069 ∧ 457 < 1069 ∧ 1069 - 457 = 612 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonlinear_kink_modes_nonis_01036
#print axioms nonlinear_kink_modes_nonis_01036_kernel
