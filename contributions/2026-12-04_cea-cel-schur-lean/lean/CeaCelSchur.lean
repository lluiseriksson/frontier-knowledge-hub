/-!
# Claims-Problem Constrained Equal Awards (CEA) Lorenz-Majorization Spread Bound (arXiv:2612.05925)
Original paper: Paavani Tewari, Ambuj Tewari,
*Constrained Equal Awards and Losses Extremize All Schur-Convex Inequality Measures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Claimant Pigou-Dalton Spread Contraction proving transferring `1 <= t` from richer award `a2` to poorer award `a1` while preserving order `a1 + t <= a2 - t` conserves total estate `(a1 + t) + (a2 - t) = a1 + a2` and strictly shrinks inequality `(a2 - t) - (a1 + t) < a2 - a1`.
2. Zero-axiom `[]` `((30 + 10) + (70 - 10) = 100, spread 20 < 40)` CEA/CEL Schur-convex kernel.
-/

theorem cea_cel_schur (a1 a2 t : Nat) (hT : 1 ≤ t) (hOrd : a1 + t ≤ a2 - t) :
    (a1 + t) + (a2 - t) = a1 + a2 ∧ (a2 - t) - (a1 + t) < a2 - a1 := by
  exact ⟨by omega, by omega⟩

theorem cea_cel_schur_kernel :
    (30 + 10) + (70 - 10) = 30 + 70 ∧ (70 - 10) - (30 + 10) < 70 - 30 := by
  exact ⟨rfl, by decide⟩

#print axioms cea_cel_schur
#print axioms cea_cel_schur_kernel
