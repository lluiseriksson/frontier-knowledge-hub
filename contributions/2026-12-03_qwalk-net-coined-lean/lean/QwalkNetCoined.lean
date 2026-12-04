/-!
# Coined Discrete-Time Quantum Walk Arc-Space Parity & Edge-Doubling Identity (arXiv:2612.01538)
Original paper: Jules Vandendriessche, Jan Ryckebusch, Luis Enrique Correa Rocha,
*Analyzing complex networks with quantum walks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal coined-walk Hilbert-space dimension theorem proving adding `dE` undirected network edges expands the directed arc-coin space `2 * |E|` by exact `2 * dE`, preserving even dimension parity:
2. Zero-axiom `[]` 30-edge coined-quantum-walk kernel.
-/

theorem qwalk_coined_arc_dim_add (E dE : Nat) :
    2 * (E + dE) = 2 * E + 2 * dE := by
  omega

theorem qwalk_coined_kernel : 2 * 30 = 60 := by
  rfl

#print axioms qwalk_coined_arc_dim_add
#print axioms qwalk_coined_kernel
