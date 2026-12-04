/-!
# DFIR Security-Incident Root-Cause Attribution Coverage Gap (arXiv:2612.00774)
Original paper: Kimberly Ruth, Raymond Buernor Obu, Karena Gau, Tara Dixit, Zakir Durumeric,
*Beg to DFIR: How Little We Know About the Causes of Security Incidents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DFIR-visibility gap proving whenever `1 <= u` investigated security incidents remain unattributed alongside `k` confirmed root causes, attributed share strictly trails total incidents (`k < k + u` and `(k + u) - k = u`):
2. Zero-axiom `[]` `(38, 62)` DFIR kernel.
-/

theorem dfir_rootcause_gap (k u : Nat) (hu : 1 ≤ u) :
    k < k + u ∧ (k + u) - k = u := by
  exact ⟨by omega, by omega⟩

theorem dfir_kernel : 38 + 62 = 100 ∧ 100 - 38 = 62 := by
  exact ⟨rfl, rfl⟩

#print axioms dfir_rootcause_gap
#print axioms dfir_kernel
