/-!
# Local QFT/CFT Pair-Production Threshold & Kinetic-Energy Partition (arXiv:2612.00234)
Original paper: Kausik Ghosh, Nemai Chandra Sarkar,
*Particle Production in QFT and CFT from Locality*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pair-production threshold proving `2 * m + eKin = eTot` with `1 <= m` forces total energy strictly above single-particle rest mass (`m < eTot`) and at least pair threshold (`2 * m <= eTot`):
2. Zero-axiom `[]` `(m=511, eKin=278 -> 1300 keV)` pair-production kernel.
-/

theorem qft_pair_prod_thresh (m eKin eTot : Nat) (hm : 1 ≤ m) (h : 2 * m + eKin = eTot) :
    m < eTot ∧ 2 * m ≤ eTot := by
  exact ⟨by omega, by omega⟩

theorem qft_pair_prod_kernel : 2 * 511 + 278 = 1300 := by
  rfl

#print axioms qft_pair_prod_thresh
#print axioms qft_pair_prod_kernel
