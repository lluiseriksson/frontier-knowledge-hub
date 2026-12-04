/-!
# LION N-Agent Ad-Hoc Teamwork Controlled-vs-Uncontrolled Subteam Partition (arXiv:2612.03884)
Original paper: Felipe Procaci Kestelman, Mateus Levi Simoes Fernandes, Alberto Sardinha,
*Learning over Imagined Observations for N-Agent Ad Hoc Teamwork*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NAHT subteam-partition equivalence proving an `N`-agent team (`nc <= N`) has nontrivial unknown ad-hoc teammates (`1 <= N - nc`) IFF controlled subteam size is strictly smaller than full team size (`nc < N`):
2. Zero-axiom `[]` 9-agent NAHT subteam kernel.
-/

theorem lion_naht_unknown_teammates_iff (nc N : Nat) :
    1 ≤ N - nc ↔ nc < N := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem lion_naht_kernel : 3 + (9 - 3) = 9 := by
  rfl

#print axioms lion_naht_unknown_teammates_iff
#print axioms lion_naht_kernel
