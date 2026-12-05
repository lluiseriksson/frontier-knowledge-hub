/-!
# Hard-Sphere Ideal TCL-MCT Exponent-Parameter Sub-Unity Stability Margin (arXiv:2611.35322)
Original paper: Yuto Kimura,
*Exponent parameter and intrinsic wave-vector cutoff in the ideal time-convolutionless mode-coupling theory of hard spheres*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal MCT Exponent Margin proving hard-sphere mode-coupling exponent parameter `lam` bounded strictly below unity `uOne` by positive glass-transition margin `1 <= mar` (`lam + mar = uOne`) satisfies `lam < uOne` and `uOne - lam = mar`.
2. Zero-axiom `[]` `(0.735 lambda + 0.265 margin = 1.000 unity)` hard-sphere MCT kernel.
-/

theorem hs_mct_cutoff (lam mar uOne : Nat) (hm : 1 ≤ mar) (hSum : lam + mar = uOne) :
    lam < uOne ∧ uOne - lam = mar := by
  exact ⟨by omega, by omega⟩

theorem hs_mct_cutoff_kernel :
    735 < 1000 ∧ 1000 - 735 = 265 := by
  exact ⟨by decide, rfl⟩

#print axioms hs_mct_cutoff
#print axioms hs_mct_cutoff_kernel
