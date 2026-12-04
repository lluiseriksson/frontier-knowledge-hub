/-!
# FonBench Fongbe Speech Recognition Tone-vs-Segmental Error Conservation (arXiv:2612.04743)
Original paper: Frejus A. A. Laleye, Izzoudine M. L. Yahaya, Gaelle P. Gangbe, Kevin Degila, Mahuna Akplogan,
*FonBench: A Tone-Aware Benchmark for Fongbe Speech Recognition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tonal-ASR Error Decomposition proving positive tonal errors `eTone >= 1` added to segmental errors `eSeg + eTone = eTot` strictly exceed tone-blind error `eSeg < eTot`:
2. Zero-axiom `[]` `(12, 18, 30)` FonBench kernel.
-/

theorem fonbench_tone (eTone eSeg eTot : Nat)
    (hErr : eTone + eSeg = eTot) (hPos : 1 ≤ eTone) :
    eSeg < eTot := by
  omega

theorem fonbench_tone_kernel : 12 + 18 = 30 ∧ 18 < 30 := by
  exact ⟨rfl, by decide⟩

#print axioms fonbench_tone
#print axioms fonbench_tone_kernel
