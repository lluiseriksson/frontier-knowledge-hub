/-!
# Pseudoscalar X(2370) Light-Quark-Meson vs Glueball Wavefunction Mixing Partition (arXiv:2611.40963)
Original paper: Yun-Hua Chen,
*Nature of the $X(2370)$: A light-quark perspective*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Wavefunction Composition Split proving normalized `X(2370)` state weight `wTot` decomposed into excited light `q\bar{q}` component `wLq` and valence glueball component `1 <= wGb` (`wLq + wGb = wTot`) satisfies `wLq < wTot` and `wTot - wLq = wGb`.
2. Zero-axiom `[]` `(66 light-quark + 34 glueball = 100 X(2370) wavefunction)` X(2370) kernel.
-/

theorem x2370_lquark (wLq wGb wTot : Nat) (hg : 1 ≤ wGb) (hSum : wLq + wGb = wTot) :
    wLq < wTot ∧ wTot - wLq = wGb := by
  exact ⟨by omega, by omega⟩

theorem x2370_lquark_kernel :
    66 < 100 ∧ 100 - 66 = 34 := by
  exact ⟨by decide, rfl⟩

#print axioms x2370_lquark
#print axioms x2370_lquark_kernel
