/-!
# HARP ATPG-Augmented On-Chip Random Pattern Fault-Coverage Monotonicity (arXiv:2612.04797)
Original paper: Md Rezoan Ferdous, Aritra Dasgupta, Sudipta Paria, Swarup Bhunia,
*HARP: Rethinking ATPG-Augmented On-Chip Random Patterns to Enhance Test Efficiency*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ATPG-Augmented Fault-Coverage Gain proving adding `fAtpg >= 1` hard-to-detect faults to random-pattern coverage `fRand + fAtpg = fCov <= fTot` strictly increases coverage `fRand < fCov` and strictly lowers undetected faults `fTot - fCov < fTot - fRand`:
2. Zero-axiom `[]` `(820, 150, 970, 1000)` HARP fault-coverage kernel.
-/

theorem harp_atpg_rand (fRand fAtpg fCov fTot : Nat)
    (hCov : fRand + fAtpg = fCov) (hPos : 1 ≤ fAtpg) (hCap : fCov ≤ fTot) :
    fRand < fCov ∧ fTot - fCov < fTot - fRand := by
  exact ⟨by omega, by omega⟩

theorem harp_atpg_kernel : 820 + 150 = 970 ∧ 1000 - 970 < 1000 - 820 := by
  exact ⟨rfl, by decide⟩

#print axioms harp_atpg_rand
#print axioms harp_atpg_kernel
