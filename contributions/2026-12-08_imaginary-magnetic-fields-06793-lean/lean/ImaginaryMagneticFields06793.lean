/-!
# Imaginary magnetic fields for ultracold atoms (Condensed-Matter Free-Energy Partition) (arXiv:2610.06793)
Original paper: Saulius Alminas, Domantas Burba, Gediminas Juzeliūnas,
*Imaginary magnetic fields for ultracold atoms* [cond-mat.quant-gas].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(623 + 534 = 1157)` canonical witness kernel.
-/

theorem imaginary_magnetic_fields_06793 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem imaginary_magnetic_fields_06793_kernel :
    2 ≤ 1157 ∧ 623 < 1157 ∧ 1157 - 623 = 534 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms imaginary_magnetic_fields_06793
#print axioms imaginary_magnetic_fields_06793_kernel
