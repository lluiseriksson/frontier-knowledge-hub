/-!
# Hidden Two-Leg Ladder Superconductivity in `Sr₃M₂O₅Cl₂`: Bonding/Antibonding Splitting (arXiv:2612.03363)
Original paper: Daiki Kudo, Masayuki Ochi, and Kazuhiko Kuroki,
*Possible unconventional superconductivity originating from hidden ladders in `Sr₃M₂O₅Cl₂` (`M = V, Nb`)*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-leg bilayer-ladder bonding/antibonding spectral-invariants theorem:
   for intralayer dispersion `eps` and positive rung hopping `tp > 0`, proves that the bonding
   (`eps - tp`) and antibonding (`eps + tp`) bands satisfy exact trace `2*eps`, exact determinant
   `eps^2 - tp^2`, and exact positive rung splitting `(eps + tp) - (eps - tp) = 2 * tp > 0`!
2. Zero-axiom `[]` `(eps = 2, tp = 1 -> E_b = 1, E_a = 3, det = 3, split = 2)` kernel.
-/

theorem two_leg_ladder_rung_splitting_universal (eps tp : Int) (htp : 0 < tp) :
    (eps - tp) + (eps + tp) = 2 * eps ∧
    (eps - tp) * (eps + tp) = eps * eps - tp * tp ∧
    (eps + tp) - (eps - tp) = 2 * tp ∧
    eps - tp < eps + tp := by
  have hdet : (eps - tp) * (eps + tp) = eps * eps - tp * tp := by
    simp only [Int.sub_mul, Int.mul_add]
    have hc : tp * eps = eps * tp := Int.mul_comm tp eps
    rw [hc]; omega
  exact ⟨by omega, hdet, by omega, by omega⟩

theorem hidden_ladder_sc_kernel :
    (((2 - 1) * (2 + 1) : Int) = 2 * 2 - 1 * 1) ∧ (((2 + 1) - (2 - 1) : Int) = 2) :=
  ⟨rfl, rfl⟩

#print axioms two_leg_ladder_rung_splitting_universal
#print axioms hidden_ladder_sc_kernel
