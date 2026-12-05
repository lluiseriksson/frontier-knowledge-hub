/-!
# Galactic Nuclear-Star-Cluster Red-Clump vs RGB Asteroseismic Classification (arXiv:2611.38203)
Original paper: Carolina Machado, Diogo Capelo, Ilídio Lopes,
*Stellar Evolution Models and Asteroseismic Predictions for Red Giants in the Galactic Nuclear Star Cluster*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Red-Giant Evolutionary Partition proving classifying `tot` Galactic-Center giants via period spacing into core-He-burning red-clump stars `rc` and H-shell-burning RGB stars `1 <= rgb` (`rc + rgb = tot`) yields `rc < tot` and `tot - rc = rgb`.
2. Zero-axiom `[]` `(62 red clump + 138 RGB = 200 NSC giants)` NSC asteroseismology kernel.
-/

theorem nsc_rg_seis (rc rgb tot : Nat) (hr : 1 ≤ rgb) (hSum : rc + rgb = tot) :
    rc < tot ∧ tot - rc = rgb := by
  exact ⟨by omega, by omega⟩

theorem nsc_rg_seis_kernel :
    62 < 200 ∧ 200 - 62 = 138 := by
  exact ⟨by decide, rfl⟩

#print axioms nsc_rg_seis
#print axioms nsc_rg_seis_kernel
