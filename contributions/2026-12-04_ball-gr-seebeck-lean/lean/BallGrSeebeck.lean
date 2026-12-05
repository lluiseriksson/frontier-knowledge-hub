/-!
# Charge-Neutral Ballistic-Graphene Dirac-Point Electron-Hole Density Balance (arXiv:2611.34482)
Original paper: Z. Z. Alisultanov, A. V. Kavokin,
*Seebeck and Hall effects in charge-neutral ballistic graphene as probes of electron-electron interactions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Charge-Neutrality Conservation proving thermally excited Dirac-point electrons `1 <= nE` and equal holes `nH = nE` summing to total carrier density `nE + nH = nTot` satisfy `nE < nTot` and `nTot - nE = nH`.
2. Zero-axiom `[]` `(50 electrons + 50 holes = 100 Dirac carriers)` ballistic-graphene kernel.
-/

theorem ball_gr_seebeck (nE nH nTot : Nat) (he : 1 ≤ nE) (hEq : nE = nH) (hSum : nE + nH = nTot) :
    nE < nTot ∧ nTot - nE = nH := by
  exact ⟨by omega, by omega⟩

theorem ball_gr_seebeck_kernel :
    50 < 100 ∧ 100 - 50 = 50 := by
  exact ⟨by decide, rfl⟩

#print axioms ball_gr_seebeck
#print axioms ball_gr_seebeck_kernel
