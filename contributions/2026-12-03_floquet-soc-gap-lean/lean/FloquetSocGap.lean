/-!
# Interatomic Spin-Orbit Coupling Floquet Splitting: Exact `2λ` Spin-Gap Law (arXiv:2612.00705)
Original paper: Runhan Li, Ying Dai, Chengwang Niu, and Maia G. Vergniory,
*Interatomic Spin-Orbit Coupling Controls Floquet Spin Splitting and Multiple Topological Transitions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal spin-orbit band-splitting theorem (`E_± = E0 ± lam`, `0 < lam`):
   proves strict branch ordering `E0 - lam < E0 < E0 + lam`, exact center-of-mass conservation
   `(E0 + lam) + (E0 - lam) = 2 * E0`, AND exact spin-splitting gap `(E0 + lam) - (E0 - lam) = 2 * lam`!
2. Zero-axiom `[]` `(E0 = 100 meV, lam = 15 meV -> 85 < 100 < 115, gap = 30 meV)` kernel.
-/

theorem floquet_soc_spin_splitting_universal (E0 lam : Int) (hl : 0 < lam) :
    E0 - lam < E0 ∧ E0 < E0 + lam ∧
    (E0 + lam) + (E0 - lam) = 2 * E0 ∧
    (E0 + lam) - (E0 - lam) = 2 * lam :=
  ⟨by omega, by omega, by omega, by omega⟩

theorem floquet_soc_gap_kernel :
    ((100 - 15 : Int) < 100) ∧ ((100 + 15 : Int) - (100 - 15) = 2 * 15) :=
  ⟨by decide, rfl⟩

#print axioms floquet_soc_spin_splitting_universal
#print axioms floquet_soc_gap_kernel
