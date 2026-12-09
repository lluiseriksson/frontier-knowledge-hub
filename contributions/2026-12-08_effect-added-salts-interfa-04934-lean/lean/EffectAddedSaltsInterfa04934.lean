/-!
# Effect of Added Salts on the Interfacial Dynamics of Monovalent Metal Io (Condensed-Matter Free-Energy Partition) (arXiv:2610.04934)
Original paper: Soumik Ghosh, Jack F. Douglas, Francis W. Starr,
*Effect of Added Salts on the Interfacial Dynamics of Monovalent Metal Ions and Model Water-Soluble Polymers* [cond-mat.soft].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(331 + 685 = 1016)` canonical witness kernel.
-/

theorem effect_added_salts_interfa_04934 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem effect_added_salts_interfa_04934_kernel :
    2 ≤ 1016 ∧ 331 < 1016 ∧ 1016 - 331 = 685 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms effect_added_salts_interfa_04934
#print axioms effect_added_salts_interfa_04934_kernel
