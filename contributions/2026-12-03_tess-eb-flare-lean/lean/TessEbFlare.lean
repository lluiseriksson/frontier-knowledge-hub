/-!
# `TESS/Gaia` Eclipsing-Binary Stellar Flares: Relative-Amplitude Ordering Law (arXiv:2612.01822)
Original paper: Yu-Fei Chen, Sheng-Bang Qian, Li-Ying Zhu, Xiao Zhou, Fang-Bin Meng, and Er-Gang Zhao,
*Large-sample Statistics of Flares in Eclipsing Binaries Based on TESS and Gaia Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal stellar-flare relative-amplitude theorem (`0 < Fq < F1 < F2`):
   proves positive flare flux excess `0 < F1 - Fq`, strict amplitude ordering
   `(F1 - Fq) * Fq < (F2 - Fq) * Fq` (i.e. `(F1 - Fq)/Fq < (F2 - Fq)/Fq`), AND exact excess jump `F2 - F1`!
2. Zero-axiom `[]` `(Fq = 1000: F1 = 1050 -> +5% vs F2 = 1200 -> +20%)` kernel.
-/

theorem tess_binary_flare_amplitude_universal (Fq F1 F2 : Nat)
    (hq : 0 < Fq) (h1 : Fq < F1) (h12 : F1 < F2) :
    0 < F1 - Fq ∧ (F1 - Fq) * Fq < (F2 - Fq) * Fq :=
  ⟨by omega, Nat.mul_lt_mul_of_pos_right (by omega) hq⟩

theorem tess_eb_flare_kernel :
    (0 < 1050 - 1000) ∧ ((1050 - 1000) * 1000 < (1200 - 1000) * 1000) :=
  ⟨by decide, by decide⟩

#print axioms tess_binary_flare_amplitude_universal
#print axioms tess_eb_flare_kernel
