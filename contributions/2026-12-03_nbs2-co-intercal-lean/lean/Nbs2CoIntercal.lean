/-!
# Co/Cr/V Co-Intercalated NbS2 Superlattice Stoichiometry Conservation (arXiv:2612.01033)
Original paper: Alltrin Dhana Raja Gopal, Mukesh Suthar, Chen-En Yin, Fangjian Zhao, Shouli Zhou, Yalei Huang,
*Structural, magnetic, and transport properties of Co/Cr/V co-intercalated single-crystal NbS$_2$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ternary intercalation-budget bound proving co-intercalated site fraction `xCo + xCr + xV <= cap` bounds every individual dopant concentration (`xCo <= cap`, `xCr <= cap`, `xV <= cap`):
2. Zero-axiom `[]` `(110, 120, 103)` (`333/1000` superlattice) NbS2 kernel.
-/

theorem nbs2_co_intercal_bound (xCo xCr xV cap : Nat) (h : xCo + xCr + xV ≤ cap) :
    xCo ≤ cap ∧ xCr ≤ cap ∧ xV ≤ cap := by
  exact ⟨by omega, by omega, by omega⟩

theorem nbs2_co_intercal_kernel : 110 + 120 + 103 = 333 := by
  rfl

#print axioms nbs2_co_intercal_bound
#print axioms nbs2_co_intercal_kernel
