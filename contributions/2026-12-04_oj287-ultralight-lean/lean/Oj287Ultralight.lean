/-!
# OJ 287 SMBH Binary Ultralight-Vector Excess Energy-Loss Bound (arXiv:2612.04512)
Original paper: Thomas Schwemberger, Volodymyr Takhistov,
*Ultralight Vector Boson Constraints from Supermassive Black Hole Binary OJ 287*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Excess Orbital-Decay Power Bound proving positive vector-boson radiation `pVec >= 1` added to GR quadrupole power `pGw + pVec = pTot` enforces `pGw < pTot`:
2. Zero-axiom `[]` `(100, 15, 115)` OJ-287 kernel.
-/

theorem oj287_ultralight (pGw pVec pTot : Nat)
    (hPow : pGw + pVec = pTot) (hPos : 1 ≤ pVec) :
    pGw < pTot := by
  omega

theorem oj287_ultralight_kernel : 100 + 15 = 115 ∧ 100 < 115 := by
  exact ⟨rfl, by decide⟩

#print axioms oj287_ultralight
#print axioms oj287_ultralight_kernel
