/-!
# Paxa PoopeyASR Syllable-Rate Acoustic Downsampling Token-Reduction Bound (arXiv:2612.05198)
Original paper: Pakorn Nathong (Paxa Labs), Phatrasek Jirabovonvisut (Paxa Labs), Chompakorn Chaksangchaichot (VISAI AI),
*Paxa PoopeyASR: A Syllable-Rate Speech Recognizer for Thai and English*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Syllable-Rate Sequence Compression proving operating at syllable rate `nSyl >= 1` vs `r >= 2` times denser frame rate `nFr = r * nSyl` strictly cuts both sequence length `nSyl < nFr` and quadratic attention `nSyl * nSyl < nFr * nFr`:
2. Zero-axiom `[]` `(nSyl = 5, r = 10, nFr = 50)` Paxa syllable-ASR kernel.
-/

theorem paxa_syl_asr (nSyl r : Nat) (hS : 1 ≤ nSyl) (hR : 2 ≤ r) :
    nSyl < r * nSyl ∧ nSyl * nSyl < (r * nSyl) * (r * nSyl) := by
  have h1 : 1 * nSyl < r * nSyl := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  have hLt : nSyl < r * nSyl := by simpa [Nat.one_mul] using h1
  have hSq1 : nSyl * nSyl ≤ nSyl * (r * nSyl) := Nat.mul_le_mul_left nSyl (by omega)
  have hSq2 : nSyl * (r * nSyl) < (r * nSyl) * (r * nSyl) := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, Nat.lt_of_le_of_lt hSq1 hSq2⟩

theorem paxa_syl_kernel : 5 < 10 * 5 ∧ 5 * 5 < (10 * 5) * (10 * 5) := by
  exact ⟨by decide, by decide⟩

#print axioms paxa_syl_asr
#print axioms paxa_syl_kernel
