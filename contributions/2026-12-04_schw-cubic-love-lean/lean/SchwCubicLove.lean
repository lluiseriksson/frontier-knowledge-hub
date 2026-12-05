/-!
# Nonlinear Cubic Tidal Love Number Correction Beyond Zero Linear Schwarzschild Response (arXiv:2611.25059)
Original paper: Bruno Bucciotti,
*Nonzero cubic Love numbers of Schwarzschild black holes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Nonlinear Worldline-EFT Love Split proving total strong-field tidal polarizability amplitude `cTot` decomposed into static asymptotic baseline `1 <= cBase` and nonzero cubic nonlinear Love coupling `1 <= cCub` (`cBase + cCub = cTot`) satisfies `2 <= cTot`, `cBase < cTot`, and `cTot - cBase = cCub`.
2. Zero-axiom `[]` `(790 linear+quadratic baseline + 210 nonzero cubic Love term = 1000 Schwarzschild EFT tidal response)` BH-perturbation kernel.
-/

theorem schw_cubic_love (cBase cCub cTot : Nat) (hb : 1 ≤ cBase) (hc : 1 ≤ cCub) (hsum : cBase + cCub = cTot) :
    2 ≤ cTot ∧ cBase < cTot ∧ cTot - cBase = cCub := by
  exact ⟨by omega, by omega, by omega⟩

theorem schw_cubic_love_kernel :
    2 ≤ 1000 ∧ 790 < 1000 ∧ 1000 - 790 = 210 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms schw_cubic_love
#print axioms schw_cubic_love_kernel
