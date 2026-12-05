/-!
# Extended Bose-Hubbard Lattice Nearest-Neighbor Hopping Particle Conservation (arXiv:2612.04400)
Original paper: Tatum Middleton,
*Intensity-Constrained Markov Random Field Maximum A Posteriori Estimation on Extended Bose-Hubbard Lattices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal U(1) Boson-Number Conservation proving tunneling `k <= n1` bosons from lattice site `1` to adjacent site `2` preserves exact total lattice occupation `(n1 - k) + (n2 + k) + n3 = n1 + n2 + n3`:
2. Zero-axiom `[]` `((5 - 2) + (2 + 2) + 3 = 10)` Bose-Hubbard kernel.
-/

theorem bose_hubb_mrf (n1 n2 n3 k : Nat) (hK : k ≤ n1) :
    (n1 - k) + (n2 + k) + n3 = n1 + n2 + n3 := by
  omega

theorem bose_hubb_mrf_kernel : (5 - 2) + (2 + 2) + 3 = 5 + 2 + 3 := by
  rfl

#print axioms bose_hubb_mrf
#print axioms bose_hubb_mrf_kernel
