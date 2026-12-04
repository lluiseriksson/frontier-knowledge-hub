/-!
# Quasar J1322 Multi-Epoch BAL-Variability Baseline-Span Additivity (arXiv:2612.00217)
Original paper: Pathayappura Aromal, Chanuntorn Pumpo, Sarah C. Gallagher, Karen M. Leighly, Hyunseop Choi, Donald M. Terndrup,
*Two Decades of a Changing Wind: A Spectral-synthesis Analysis of Broad Absorption Line Variability in the Quasar J132216.25+052446.3*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-epoch baseline composition proving ordered spectroscopic epochs `t1 < t2 < t3` satisfy exact baseline additivity `(t2 - t1) + (t3 - t2) = t3 - t1` and total duration `2 <= t3 - t1`:
2. Zero-axiom `[]` `(2001, 2012, 2023 -> 22 yr)` quasar-BAL kernel.
-/

theorem qso_bal_epoch_add (t1 t2 t3 : Nat) (h1 : t1 < t2) (h2 : t2 < t3) :
    (t2 - t1) + (t3 - t2) = t3 - t1 ∧ 2 ≤ t3 - t1 := by
  exact ⟨by omega, by omega⟩

theorem qso_bal_kernel : (2012 - 2001) + (2023 - 2012) = 2023 - 2001 := by
  rfl

#print axioms qso_bal_epoch_add
#print axioms qso_bal_kernel
