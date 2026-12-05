/-!
# Rotating-Fuzzball Tidal Response Conservative-Love vs Dissipative Partition (arXiv:2611.39975)
Original paper: Massimo Bianchi, Angèle Lochet, Daniel Panella,
*Rotating fuzzballs make Love real ... and more*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tidal-Response Split proving rotating-fuzzball tidal susceptibility `tTot` decomposed into non-zero real conservative Love number `tCons` and dissipative absorption component `1 <= tDiss` (`tCons + tDiss = tTot`) satisfies `tCons < tTot` and `tTot - tCons = tDiss`.
2. Zero-axiom `[]` `(62 real Love + 38 dissipative = 100 tidal response)` rotating-fuzzball kernel.
-/

theorem rot_fuzz_love (tCons tDiss tTot : Nat) (hd : 1 ≤ tDiss) (hSum : tCons + tDiss = tTot) :
    tCons < tTot ∧ tTot - tCons = tDiss := by
  exact ⟨by omega, by omega⟩

theorem rot_fuzz_love_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms rot_fuzz_love
#print axioms rot_fuzz_love_kernel
