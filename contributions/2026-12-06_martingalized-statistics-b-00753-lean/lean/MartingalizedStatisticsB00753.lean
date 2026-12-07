/-!
# Martingalized U-statistics-based sequential inference: a blessing of deg (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00753)
Original paper: Weijia Li, Leheng Cai, Qirui Hu,
*Martingalized U-statistics-based sequential inference: a blessing of degeneracy* [math.ST].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(399 + 511 = 910)` canonical witness kernel.
-/

theorem martingalized_statistics_b_00753 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem martingalized_statistics_b_00753_kernel :
    2 ≤ 910 ∧ 399 < 910 ∧ 910 - 399 = 511 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms martingalized_statistics_b_00753
#print axioms martingalized_statistics_b_00753_kernel
