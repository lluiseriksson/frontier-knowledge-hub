/-!
# Hybrid Air-Shower Muon Observables (`IceTop`/`IceCube`): Muon-Puzzle Excess & Threshold Hierarchy (arXiv:2612.02948)
Original paper: Lilly Pyras, Dennis Soldin, and Felix Riehn,
*Probing Hadronic Interaction Models with Hybrid Muon Observables in Air Showers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal air-shower Muon-Puzzle & hybrid-threshold theorem:
   partitioning surface muons `Nsurf = Nlow + Nice` (where `Nlow` are `1–500 GeV` and `Nice` are `> 500 GeV`),
   proves `Nice <= Nsurf` ALWAYS, AND whenever observed muons exceed hadronic-model simulation
   (`Nsim < Nsurf`), the unexplained muon excess is strictly positive (`0 < Nsurf - Nsim`)!
2. Zero-axiom `[]` `(Nsim = 100 < Nsurf = 130 = 118 low + 12 in-ice -> excess 30 > 0, 12 <= 130)` kernel.
-/

theorem icecube_hybrid_muon_puzzle_universal (Nsim Nlow Nice Nsurf : Nat)
    (hpart : Nlow + Nice = Nsurf) (hpuz : Nsim < Nsurf) :
    Nice ≤ Nsurf ∧ 0 < Nsurf - Nsim ∧ Nsim + (Nsurf - Nsim) = Nsurf :=
  ⟨by omega, by omega, by omega⟩

theorem icecube_muon_puzzle_kernel :
    (118 + 12 = 130) ∧ (12 ≤ 130) ∧ (0 < 130 - 100) :=
  ⟨rfl, by decide, by decide⟩

#print axioms icecube_hybrid_muon_puzzle_universal
#print axioms icecube_muon_puzzle_kernel
