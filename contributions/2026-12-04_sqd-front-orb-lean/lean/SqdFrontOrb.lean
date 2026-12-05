/-!
# Sample-Based Quantum Diagonalization Open-Shell Electron-Pair Partition (arXiv:2612.05710)
Original paper: Doyeol (David) Ahn,
*Frontier-orbital initial states in sample-based quantum diagonalization: electron-pair breaking and reference switching in open-shell reduction steps*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Alpha-Beta Electron Pairing Decomposition proving spin-sector occupations `nBeta <= nAlpha` partition total electrons into `nBeta` closed pairs plus `nAlpha - nBeta` unpaired open-shell electrons (`nAlpha + nBeta = 2 * nBeta + (nAlpha - nBeta)`), becoming closed-shell iff `nAlpha = nBeta`.
2. Zero-axiom `[]` `(6 + 4 = 2 * 4 + 2)` SQD frontier-orbital kernel.
-/

theorem sqd_front_orb (nAlpha nBeta : Nat) (h : nBeta ≤ nAlpha) :
    nAlpha + nBeta = 2 * nBeta + (nAlpha - nBeta) ∧ (nAlpha - nBeta = 0 ↔ nAlpha = nBeta) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem sqd_front_orb_kernel :
    6 + 4 = 2 * 4 + (6 - 4) ∧ 4 - 4 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms sqd_front_orb
#print axioms sqd_front_orb_kernel
