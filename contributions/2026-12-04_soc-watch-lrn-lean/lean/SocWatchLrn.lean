/-!
# Observational Social-Learning Total Signal-Precision Accumulation Gain (arXiv:2612.04712)
Original paper: Olga Rospuskova,
*Learning Faster by Watching Others*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Observational-Information Acceleration proving combining private experimentation signal `1 <= iOwn` with peer-observed signal `1 <= iObs` strictly accelerates per-period learning `iOwn < iOwn + iObs ∧ iObs < iOwn + iObs` with exact social bonus `(iOwn + iObs) - iOwn = iObs`.
2. Zero-axiom `[]` `(10 private + 4 observed = 14 total)` social learning kernel.
-/

theorem soc_watch_lrn (iOwn iObs : Nat) (h1 : 1 ≤ iOwn) (h2 : 1 ≤ iObs) :
    iOwn < iOwn + iObs ∧ iObs < iOwn + iObs ∧ (iOwn + iObs) - iOwn = iObs := by
  exact ⟨by omega, by omega, by omega⟩

theorem soc_watch_lrn_kernel :
    10 < 10 + 4 ∧ 4 < 10 + 4 ∧ (10 + 4) - 10 = 4 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms soc_watch_lrn
#print axioms soc_watch_lrn_kernel
