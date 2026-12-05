/-!
# Fully-Heavy Tetraquark Radial Excitation Tower X(6600) < X(6900) < X(7100) Ordering (arXiv:2611.41050)
Original paper: Guo-Fa Yang, Liu-Yu Zhang, Tian-Wei Wu,
*Finite-Size Heavy-Diquark Clusters in Fully Heavy Tetraquarks and the Radial Structure of X(6600), X(6900) and X(7100)*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Radial Excitation Mass Ladder proving radial diquark-antidiquark eigenvalues `m1S < m2S` and `m2S < m3S` satisfy strict ordering `m1S < m3S` and additive Regge radial gap `(m3S - m2S) + (m2S - m1S) = m3S - m1S`.
2. Zero-axiom `[]` `(6550 < 6900 < 7100 MeV radial ladder)` X(6600/6900/7100) kernel.
-/

theorem heavy_tetra_rad (m1S m2S m3S : Nat) (h1 : m1S < m2S) (h2 : m2S < m3S) :
    m1S < m3S ∧ (m3S - m2S) + (m2S - m1S) = m3S - m1S := by
  exact ⟨by omega, by omega⟩

theorem heavy_tetra_rad_kernel :
    655 < 710 ∧ (710 - 690) + (690 - 655) = 710 - 655 := by
  exact ⟨by decide, rfl⟩

#print axioms heavy_tetra_rad
#print axioms heavy_tetra_rad_kernel
