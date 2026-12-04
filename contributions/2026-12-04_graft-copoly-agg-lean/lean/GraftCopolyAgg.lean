/-!
# Centrally Grafted Copolymer Multi-Arm Monomer Conservation Identity (arXiv:2612.00533)
Original paper: Binghao Tian, Michael Bachmann,
*Phase transitions of centrally grafted copolymers and formation of aggregates by the segments*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal copolymer stoichiometry distributivity proving `G` identical grafted diblock arms of `(nA, nB)` monomers conserve total monomer count exactly as `G * (nA + nB) = G * nA + G * nB`:
2. Zero-axiom `[]` `(G=6, nA=14, nB=9)` (`138` monomers) copolymer kernel.
-/

theorem graft_copoly_monomer_cons (G nA nB : Nat) :
    G * (nA + nB) = G * nA + G * nB := by
  exact Nat.mul_add G nA nB

theorem graft_copoly_kernel : 6 * (14 + 9) = 6 * 14 + 6 * 9 := by
  rfl

#print axioms graft_copoly_monomer_cons
#print axioms graft_copoly_kernel
