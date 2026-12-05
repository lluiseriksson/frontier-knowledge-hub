/-!
# High-Energy Muon Primary Cluster Count Scaling in RPC Gas Mixtures (arXiv:2612.05188)
Original paper: Dario Stocco, Michele Pulver, Tudor Sigmund, Luca Quaglia, Christian Michael Franck,
*Cluster Densities of High-Energy Muons in CO$_2$, R-134a, and HFO-1234ze(E)*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gas-Gap Cluster Yield Dominance proving a higher cluster-density eco-gas `dLo < dHi` across active gas gap `1 <= gap` produces strictly more primary ionization clusters `gap * dLo < gap * dHi` with exact gain `gap * (dHi - dLo)`.
2. Zero-axiom `[]` `(2 * 34 + 2 * 18 = 2 * 52)` muon cluster kernel.
-/

theorem muon_clust_hfo (gap dLo dHi : Nat) (hG : 1 ≤ gap) (hD : dLo < dHi) :
    gap * dLo < gap * dHi ∧ gap * dLo + gap * (dHi - dLo) = gap * dHi := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hD (by omega), ?_⟩
  have h1 : dLo + (dHi - dLo) = dHi := by omega
  calc gap * dLo + gap * (dHi - dLo)
      = gap * (dLo + (dHi - dLo)) := (Nat.mul_add gap dLo (dHi - dLo)).symm
    _ = gap * dHi := by rw [h1]

theorem muon_clust_hfo_kernel :
    2 * 34 < 2 * 52 ∧ 2 * 34 + 2 * (52 - 34) = 2 * 52 := by
  exact ⟨by decide, rfl⟩

#print axioms muon_clust_hfo
#print axioms muon_clust_hfo_kernel
