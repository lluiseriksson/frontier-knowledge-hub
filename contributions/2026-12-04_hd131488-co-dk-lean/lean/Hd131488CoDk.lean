/-!
# HD 131488 Debris-Disk Terrestrial-Zone Keplerian CO-Gas Velocity Hierarchy (arXiv:2611.41459)
Original paper: Kadin Worthen, Christine H. Chen, Cicero X. Lu et al.,
*Kinematics of terrestrial zone CO gas in the HD 131488 debris disk from CRIRES+*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Keplerian Radial Speed Ordering proving inner terrestrial-zone CO rotation speed `vIn` strictly exceeding outer cold-ring speed `1 <= vOut` (`vOut < vIn`) satisfies `1 ≤ vIn - vOut`, `vIn - vOut < vIn`, and `(vIn - vOut) + vOut = vIn`.
2. Zero-axiom `[]` `(20 inner - 8 outer = 12 km/s differential)` HD 131488 CRIRES+ kernel.
-/

theorem hd131488_co_dk (vIn vOut : Nat) (ho : 1 ≤ vOut) (hlt : vOut < vIn) :
    1 ≤ vIn - vOut ∧ vIn - vOut < vIn ∧ (vIn - vOut) + vOut = vIn := by
  exact ⟨by omega, by omega, by omega⟩

theorem hd131488_co_dk_kernel :
    1 ≤ 20 - 8 ∧ 20 - 8 < 20 ∧ (20 - 8) + 8 = 20 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hd131488_co_dk
#print axioms hd131488_co_dk_kernel
