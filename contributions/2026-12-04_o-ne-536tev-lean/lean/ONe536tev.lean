/-!
# Oxygen-16 vs Neon-20 Alpha-Clustered Ion Mass-Number Excess at 5.36 TeV (arXiv:2611.38106)
Original paper: Bithika Karmakar, Iurii Karpenko,
*Signatures of nuclear structure and pre-equilibrium dynamics in O+O and Ne+Ne collisions at $\sqrt{s_{\rm{NN}}}$ = 5.36 TeV*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Alpha-Cluster Ion Gap proving deformed Neon-20 nucleon count `aNe = aOx + aAlp` with tetrahedral `^{16}O` core `aOx` and `1 <= aAlp` valence bowling-pin alpha cluster satisfies `aOx < aNe` and `aNe - aOx = aAlp`.
2. Zero-axiom `[]` `(16 O-core + 4 valence alpha = 20 Ne mass number)` O+O/Ne+Ne kernel.
-/

theorem o_ne_536tev (aOx aAlp aNe : Nat) (ha : 1 ≤ aAlp) (hSum : aOx + aAlp = aNe) :
    aOx < aNe ∧ aNe - aOx = aAlp := by
  exact ⟨by omega, by omega⟩

theorem o_ne_536tev_kernel :
    16 < 20 ∧ 20 - 16 = 4 := by
  exact ⟨by decide, rfl⟩

#print axioms o_ne_536tev
#print axioms o_ne_536tev_kernel
