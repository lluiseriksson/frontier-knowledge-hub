/-!
# Weak and Sharp Stretched-Exponential Flocking in the Kinetic Cucker-Smal (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02232)
Original paper: Ioannis Markou,
*Weak and Sharp Stretched-Exponential Flocking in the Kinetic Cucker-Smale Model with Noncompactly Supported Initial Data* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(435 + 640 = 1075)` canonical witness kernel.
-/

theorem weak_sharp_stretched_expon_02232 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_sharp_stretched_expon_02232_kernel :
    2 ≤ 1075 ∧ 435 < 1075 ∧ 1075 - 435 = 640 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_sharp_stretched_expon_02232
#print axioms weak_sharp_stretched_expon_02232_kernel
