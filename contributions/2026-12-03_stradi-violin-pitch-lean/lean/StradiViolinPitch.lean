/-!
# STRAdi Violin Vibrato Sub-Half-Semitone Unique Pitch Snapping (arXiv:2612.01513)
Original paper: Sein Lee, Jiyun Park, Juhan Nam,
*STRAdi: Real-Time Violin Transcription for Score Following*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal semitone-uniqueness theorem proving any vibrato-modulated pitch `p` within `(-50, +50)` cents of `100 * n` is strictly closer to `100 * n` than to either adjacent semitone `100 * (n ± 1)`:
2. Zero-axiom `[]` A4 violin vibrato snapping kernel.
-/

def absV (x : Int) : Int := if 0 ≤ x then x else -x

theorem violin_vibrato_unique_semitone (p c : Int) (hlo : c - 49 ≤ p) (hhi : p ≤ c + 49) :
    absV (p - c) < absV (p - (c + 100)) ∧ absV (p - c) < absV (p - (c - 100)) := by
  unfold absV
  constructor
  · split <;> split <;> omega
  · split <;> split <;> omega

theorem stradi_kernel : absV (6940 - 6900) < absV (6940 - 7000) ∧ absV (6860 - 6900) < absV (6860 - 6800) := by
  exact ⟨by decide, by decide⟩

#print axioms violin_vibrato_unique_semitone
#print axioms stradi_kernel
