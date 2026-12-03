/-!
# Validity-Constrained NIDS Red Teaming: Feasible-Evasion Rate Upper Bound (arXiv:2612.01796)
Original paper: Hamed Fard, Ilya Komarov, and Gerhard Wunder,
*DiffuVader: Validity-Constrained Discrete Diffusion for Flow-Level NIDS Red Teaming*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal validity-constrained NIDS evasion-rate monotonicity theorem:
   partitioning total evasive synthetic flows `Eall = Eval + Einv` (`Eall <= N`), proves:
   - True valid evasion count satisfies `Eval <= Eall <= N`,
   - Any nonzero infeasible flow artifact (`1 <= Einv`) strictly causes unconstrained evaluation to
     OVERESTIMATE true red-team evasion (`Eval < Eall`)!
2. Zero-axiom `[]` `(N = 1000, Eall = 600, Einv = 250 -> true Eval = 350 < 600)` kernel.
-/

theorem nids_valid_evasion_overestimation_universal (N Eall Eval Einv : Nat)
    (hpart : Eval + Einv = Eall) (hcap : Eall ≤ N) :
    Eval ≤ Eall ∧ Eval ≤ N ∧ (1 ≤ Einv → Eval < Eall) :=
  ⟨by omega, by omega, fun h => by omega⟩

theorem nids_valid_evasion_kernel :
    (350 + 250 = 600) ∧ (350 < 600) ∧ (600 ≤ 1000) :=
  ⟨rfl, by decide, by decide⟩

#print axioms nids_valid_evasion_overestimation_universal
#print axioms nids_valid_evasion_kernel
