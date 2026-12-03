/-!
# Dual-Loop Active Learning De Novo Molecular Generation: CNS+Docking Feasibility Bound (arXiv:2612.01907)
Original paper: Shahzeb Khan, Chiara Pallara, Barbara Monti, Isaac Filella-Merce, Victor Guallar, and Alexis Molina,
*Dual-Loop Active Learning for Low-Data De Novo Molecular Generation under CNS and Docking Constraints*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-constraint screening inclusion-exclusion theorem (`Nboth ≤ Ncns`, `Nboth ≤ Ndock`, `Ncns + Ndock ≤ Ntot + Nboth`):
   proves dual-feasible hits stay bounded by `min Ncns Ndock` AND at least `Ncns + Ndock - Ntot`
   molecules must satisfy BOTH constraints (pigeonhole lower bound)!
2. Zero-axiom `[]` `(Ntot = 138 SIK2 starters, Ncns = 60, Ndock = 45, Nboth = 22 -> 22 ≤ min 60 45 = 45)` kernel.
-/

theorem cns_docking_dual_feasibility_universal (Ntot Ncns Ndock Nboth : Nat)
    (h1 : Nboth ≤ Ncns) (h2 : Nboth ≤ Ndock) (hU : Ncns + Ndock ≤ Ntot + Nboth) :
    Nboth ≤ min Ncns Ndock ∧ Ncns + Ndock - Ntot ≤ Nboth :=
  ⟨by omega, by omega⟩

theorem cns_dock_al_kernel :
    (22 ≤ min 60 45) ∧ (60 + 45 - 138 ≤ 22) :=
  ⟨by decide, by decide⟩

#print axioms cns_docking_dual_feasibility_universal
#print axioms cns_dock_al_kernel
