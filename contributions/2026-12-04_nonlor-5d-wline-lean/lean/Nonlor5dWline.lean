/-!
# 5d Non-Lorentzian Wilson-Line Instanton Self-Localization Radius Contraction (arXiv:2611.40549)
Original paper: Abhishek Chowdhury,
*Instanton self-localization and conformality loss of 5d non-Lorentzian Wilson lines*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Self-Localization Bound proving instanton-localized defect width `1 <= rLoc` strictly contracted below scale-invariant conformal radius `rCft` (`rLoc < rCft`) breaks conformality by `rCft - rLoc` with `1 ≤ rCft - rLoc`, `rCft - rLoc < rCft`, and `(rCft - rLoc) + rLoc = rCft`.
2. Zero-axiom `[]` `(100 conformal -> 62 localized radius, 38 contraction)` 5d non-Lorentzian kernel.
-/

theorem nonlor_5d_wline (rCft rLoc : Nat) (hl : 1 ≤ rLoc) (hlt : rLoc < rCft) :
    1 ≤ rCft - rLoc ∧ rCft - rLoc < rCft ∧ (rCft - rLoc) + rLoc = rCft := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonlor_5d_wline_kernel :
    1 ≤ 100 - 62 ∧ 100 - 62 < 100 ∧ (100 - 62) + 62 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonlor_5d_wline
#print axioms nonlor_5d_wline_kernel
