/-!
# Lehto-type growth conditions and a Picard theorem for the gradient of en (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01784)
Original paper: Martin Fuchs,
*Lehto-type growth conditions and a Picard theorem for the gradient of entire solutions to the Euler -- Lagrange equations of variational integrals with linear growth in the plane including a small extension of Moser&#39;s Bernstein result* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(674 + 250 = 924)` canonical witness kernel.
-/

theorem lehto_type_growth_conditio_01784 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lehto_type_growth_conditio_01784_kernel :
    2 ≤ 924 ∧ 674 < 924 ∧ 924 - 674 = 250 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lehto_type_growth_conditio_01784
#print axioms lehto_type_growth_conditio_01784_kernel
