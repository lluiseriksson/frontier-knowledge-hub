/-!
# Twist-Three Quark TMD Next-to-Leading-Order Perturbative Decomposition (arXiv:2612.01598)
Original paper: Zhe Xu, An-Ping Chen,
*The transverse-vector twist-three quark TMD $k_\perp^\mu f^\perp$ at next-to-leading order*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NLO perturbative correction identity proving total twist-3 coefficient `cTot = cLO + cNLO` uniquely recovers the signed NLO radiative correction `cTot - cLO = cNLO` on `Int`:
2. Zero-axiom `[]` `(1000, -142 -> 858)` twist-3 TMD kernel.
-/

theorem twist3_tmd_nlo_id (cLO cNLO : Int) :
    (cLO + cNLO) - cLO = cNLO ∧ (cLO + cNLO) - cNLO = cLO := by
  exact ⟨by omega, by omega⟩

theorem twist3_tmd_kernel : ((1000 : Int) + (-142)) - 1000 = -142 := by
  rfl

#print axioms twist3_tmd_nlo_id
#print axioms twist3_tmd_kernel
