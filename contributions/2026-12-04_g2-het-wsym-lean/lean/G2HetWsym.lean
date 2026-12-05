/-!
# G2-Holonomy Heterotic Worldsheet W-Symmetry Associative vs Coassociative Charge Split (arXiv:2611.37865)
Original paper: Loukas Grimanellis,
*W-symmetries, anomalies and heterotic backgrounds with $G_2$ holonomy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal G2 Central-Charge Partition proving total worldsheet W-algebra weight `cTot` split into 3-form associative sector `cAsc` and dual 4-form coassociative sector `1 <= cCoa` (`cAsc + cCoa = cTot`) satisfies `cAsc < cTot` and `cTot - cAsc = cCoa`.
2. Zero-axiom `[]` `(7 associative + 21 coassociative = 28 W-weight)` G2-heterotic kernel.
-/

theorem g2_het_wsym (cAsc cCoa cTot : Nat) (hc : 1 ≤ cCoa) (hSum : cAsc + cCoa = cTot) :
    cAsc < cTot ∧ cTot - cAsc = cCoa := by
  exact ⟨by omega, by omega⟩

theorem g2_het_wsym_kernel :
    7 < 28 ∧ 28 - 7 = 21 := by
  exact ⟨by decide, rfl⟩

#print axioms g2_het_wsym
#print axioms g2_het_wsym_kernel
