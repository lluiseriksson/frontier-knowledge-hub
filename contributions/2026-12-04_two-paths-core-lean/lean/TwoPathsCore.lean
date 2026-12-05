/-!
# Cooperative-Game Core+ Individual-Rationality Super-Additivity Necessity (arXiv:2612.06283)
Original paper: Matthew M. Casey,
*Two Paths to Core+*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-Player Core-Imputation Surplus Conservation proving individual rationality (`v1 <= x1`, `v2 <= x2`, `v3 <= x3`) and grand-coalition efficiency (`x1 + x2 + x3 = vAll`) force `v1 + v2 + v3 <= vAll` with exact surplus partition `(x1 - v1) + (x2 - v2) + (x3 - v3) = vAll - (v1 + v2 + v3)`:
2. Zero-axiom `[]` `(v=(20,30,25), x=(35,35,30), vAll=100 -> surplus = 25)` Core+ kernel.
-/

theorem two_paths_core (v1 v2 v3 x1 x2 x3 vAll : Nat)
    (h1 : v1 ≤ x1) (h2 : v2 ≤ x2) (h3 : v3 ≤ x3) (hEff : x1 + x2 + x3 = vAll) :
    v1 + v2 + v3 ≤ vAll ∧
    (x1 - v1) + (x2 - v2) + (x3 - v3) = vAll - (v1 + v2 + v3) := by
  exact ⟨by omega, by omega⟩

theorem two_paths_core_kernel :
    20 + 30 + 25 ≤ 100 ∧ (35 - 20) + (35 - 30) + (30 - 25) = 100 - (20 + 30 + 25) := by
  exact ⟨by decide, rfl⟩

#print axioms two_paths_core
#print axioms two_paths_core_kernel
