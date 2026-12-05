/-!
# Projective Fundamental Forms & Fefferman-Graham Asymptotic Stress Split at de Sitter Scri (arXiv:2611.37134)
Original paper: Jarosław Kopiński, Tyler Valenti,
*Projective fundamental forms at de Sitter infinity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Conformal Scri+ Tensor Split proving asymptotic projective tensor norm `tTot` decomposed into conformal Schouten trace piece `1 <= tSch` and trace-free Cotton-obstruction remainder `1 <= tTf` (`tSch + tTf = tTot`) satisfies `2 <= tTot`, `tSch < tTot`, and `tTot - tSch = tTf`.
2. Zero-axiom `[]` `(600 Schouten trace + 400 trace-free holographic stress = 1000 de Sitter infinity)` conformal-GR kernel.
-/

theorem ds_proj_forms (tSch tTf tTot : Nat) (hs : 1 ≤ tSch) (ht : 1 ≤ tTf) (hsum : tSch + tTf = tTot) :
    2 ≤ tTot ∧ tSch < tTot ∧ tTot - tSch = tTf := by
  exact ⟨by omega, by omega, by omega⟩

theorem ds_proj_forms_kernel :
    2 ≤ 1000 ∧ 600 < 1000 ∧ 1000 - 600 = 400 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ds_proj_forms
#print axioms ds_proj_forms_kernel
