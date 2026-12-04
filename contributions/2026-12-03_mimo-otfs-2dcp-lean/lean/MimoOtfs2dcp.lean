/-!
# MIMO-OTFS Two-Dimensional Cyclic-Prefix Delay-Doppler Grid Expansion Identity (arXiv:2612.02153)
Original paper: Omid Aghda, Michal Szczachor, Dariusz Kania, Robin Shrestha, Mohd Adnan, Joao Guerreiro,
*MIMO-OTFS Channel Estimation as a Frequency Estimation Problem: A Pilot Design with 2D Cyclic Prefix*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D-CP resource identity proving appending delay (`cpd`) and Doppler (`cpt`) cyclic prefixes expands an `M x N` OTFS frame to `M * N + M * cpt + cpd * N + cpd * cpt`:
2. Zero-axiom `[]` `(32, 16, 4, 2)` MIMO-OTFS kernel.
-/

theorem mimo_otfs_2dcp_grid (M N cpd cpt : Nat) :
    (M + cpd) * (N + cpt) = M * N + M * cpt + cpd * N + cpd * cpt := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
  omega

theorem mimo_otfs_kernel : (32 + 4) * (16 + 2) = 648 := by
  rfl

#print axioms mimo_otfs_2dcp_grid
#print axioms mimo_otfs_kernel
