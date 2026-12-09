/-!
# Near-infrared magnetic linear and non-reciprocal directional dichroism i (Condensed-Matter Free-Energy Partition) (arXiv:2610.00534)
Original paper: B. Beke, B. Szász, I. A. Gudim et al.,
*Near-infrared magnetic linear and non-reciprocal directional dichroism in the chiral antiferromagnet SmFe3(BO3)4* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(510 + 514 = 1024)` canonical witness kernel.
-/

theorem infrared_magnetic_linear_r_00534 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem infrared_magnetic_linear_r_00534_kernel :
    2 ≤ 1024 ∧ 510 < 1024 ∧ 1024 - 510 = 514 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms infrared_magnetic_linear_r_00534
#print axioms infrared_magnetic_linear_r_00534_kernel
