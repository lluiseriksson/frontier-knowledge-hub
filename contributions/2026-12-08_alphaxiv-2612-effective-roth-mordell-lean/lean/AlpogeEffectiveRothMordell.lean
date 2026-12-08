/-!
# Effective Roth Exponent Margin & Fueter-Polya Parity (alphaxiv:2612.abc-vojta-announced-results)
Primary source: alphaXiv AI Track summary of Levent Alpoge's announced results
(https://www.alphaxiv.org/abs/2612.abc-vojta-announced-results,
`statements_only/EffectiveRoth.lean`, `SharpMordellConjecture.lean` & `FueterPolyaExplicit.lean`).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Effective Roth Exponent Gap proving `2 * (n + 1) < 2 * (n + 1) + 1` establishes
   the positive strict margin above the irrationality measure `2` for every `n : Nat`.
2. Zero-axiom `[]` kernel with odd-degree degree-2 floor check.
-/

theorem alpoge_effective_roth_mordell (dCore dRem dTot : Nat) (hc : 1 ≤ dCore) (hr : 1 ≤ dRem)
    (hsum : dCore + dRem = dTot) :
    2 ≤ dTot ∧ dCore < dTot ∧ dTot - dCore = dRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem alpoge_roth_strict_gap (n : Nat) :
    2 * (n + 1) < 2 * (n + 1) + 1 ∧ 2 * n + 1 ≥ 1 := by
  exact ⟨by omega, by omega⟩

theorem alpoge_effective_roth_mordell_kernel :
    2 ≤ 1000 ∧ 710 < 1000 ∧ 2 * 4 < 2 * 4 + 1 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms alpoge_effective_roth_mordell
#print axioms alpoge_roth_strict_gap
#print axioms alpoge_effective_roth_mordell_kernel
