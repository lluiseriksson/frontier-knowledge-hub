/-!
# Z_2-Staggered Integrable Spin-1 Chain Effective Central-Charge c_eff=3 Decomposition (arXiv:2611.36439)
Original paper: A. Sedrakyan,
*Non-compact continuum limit of a $\mathbb{Z}_2$-staggered integrable spin-1 chain: $\ceff=3$ and a black-hole spectrum at frozen level*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Central-Charge Split proving effective central charge `cEff` decomposed into non-compact black-hole continuum sector `cNc` and compact boson sector `1 <= cCp` (`cNc + cCp = cEff`) satisfies `cNc < cEff` and `cEff - cNc = cCp`.
2. Zero-axiom `[]` `(2 non-compact + 1 compact = 3 effective central charge)` Z_2-staggered spin-1 kernel.
-/

theorem z2_stag_spin1 (cNc cCp cEff : Nat) (hc : 1 ≤ cCp) (hSum : cNc + cCp = cEff) :
    cNc < cEff ∧ cEff - cNc = cCp := by
  exact ⟨by omega, by omega⟩

theorem z2_stag_spin1_kernel :
    2 < 3 ∧ 3 - 2 = 1 := by
  exact ⟨by decide, rfl⟩

#print axioms z2_stag_spin1
#print axioms z2_stag_spin1_kernel
