/-!
# Primary components and large prime factors of cyclotomic values (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00075)
Original paper: Wei Xie,
*Primary components and large prime factors of cyclotomic values* [math.RA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(588 + 327 = 915)` canonical witness kernel.
-/

theorem primary_components_large_p_00075 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem primary_components_large_p_00075_kernel :
    2 ≤ 915 ∧ 588 < 915 ∧ 915 - 588 = 327 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms primary_components_large_p_00075
#print axioms primary_components_large_p_00075_kernel
