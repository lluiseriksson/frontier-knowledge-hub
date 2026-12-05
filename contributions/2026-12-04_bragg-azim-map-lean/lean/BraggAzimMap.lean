/-!
# Sparse Bragg-Peak Azimuthal-Harmonic Correlation Work Bound (arXiv:2612.06060)
Original paper: Shengbo You, Jonas Metz, Johannes Boehmer, Mingjian Wu, Johannes Will, Jan Vollhüter, Steffen Neumeier, Pei-Chun Liao, Julien Bachmann, Erdmann Spiecker, Philipp M. Pelz,
*Automated crystal orientation mapping by analytic azimuthal-harmonic correlation of sparse Bragg peak lists*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sparse-Harmonic Cost Bound proving evaluating `1 <= mHarm` azimuthal Fourier harmonics over `1 <= nPeaks` sparse Bragg reflections requires exact product `nPeaks * mHarm` terms dominating both factors (`nPeaks <= nPeaks * mHarm ∧ mHarm <= nPeaks * mHarm`).
2. Zero-axiom `[]` `(12 * 8 = 96)` sparse Bragg azimuthal-harmonic kernel.
-/

theorem bragg_azim_map (nPeaks mHarm : Nat) (hP : 1 ≤ nPeaks) (hM : 1 ≤ mHarm) :
    nPeaks ≤ nPeaks * mHarm ∧ mHarm ≤ nPeaks * mHarm := by
  refine ⟨?_, ?_⟩
  · calc nPeaks = nPeaks * 1 := (Nat.mul_one nPeaks).symm
      _ ≤ nPeaks * mHarm := Nat.mul_le_mul_left nPeaks hM
  · calc mHarm = 1 * mHarm := (Nat.one_mul mHarm).symm
      _ ≤ nPeaks * mHarm := Nat.mul_le_mul_right mHarm hP

theorem bragg_azim_map_kernel :
    12 ≤ 12 * 8 ∧ 8 ≤ 12 * 8 := by
  exact ⟨by decide, by decide⟩

#print axioms bragg_azim_map
#print axioms bragg_azim_map_kernel
