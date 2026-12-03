/-!
# `ActiveBench` Real-Time Active 3D Reconstruction: Wall-Clock Budget Law (arXiv:2612.04350)
Original paper: Liming Kuang, Yordanka Velikova, Luca Collorone, Arthur Moreau, Eduardo Pérez-Pellitero, and Benjamin Busam,
*ActiveBench: Benchmarking Indoor Active Reconstruction in a World That Does Not Wait*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal real-time exploration-budget theorem (`Tmove + Trot + Tplan = Tbud`, `Trot, Tplan > 0`):
   proves realistic rotation and planning overhead strictly reduces available translation budget
   `Tmove < Tbud` AND exact overhead sum `Tbud - Tmove = Trot + Tplan`!
2. Zero-axiom `[]` `(Tbud = 120 s: Trot = 20 s + Tplan = 15 s -> Tmove = 85 s < 120 s)` kernel.
-/

theorem activebench_wallclock_budget_universal (Tmove Trot Tplan Tbud : Nat)
    (hr : 0 < Trot) (hp : 0 < Tplan) (hsum : Tmove + Trot + Tplan = Tbud) :
    Tmove < Tbud ∧ Tbud - Tmove = Trot + Tplan :=
  ⟨by omega, by omega⟩

theorem activebench_clock_kernel :
    (85 + 20 + 15 = 120) ∧ (85 < 120) :=
  ⟨rfl, by decide⟩

#print axioms activebench_wallclock_budget_universal
#print axioms activebench_clock_kernel
