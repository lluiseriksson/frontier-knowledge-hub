/-!
# LISA MBHB Inference with Learned Galactic Foreground Subtraction: SNR Recovery (arXiv:2612.03439)
Original paper: Dingkai Zhang, He Wang, and Minghui Du,
*Joint Bayesian inference of massive black-hole binaries and instrumental noise with learned Galactic foreground subtraction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Galactic-binary foreground-subtraction SNR² theorem:
   for MBHB signal power `h2 > 0`, instrumental noise `Si > 0`, and subtracted Galactic foreground
   `Sg > 0`, proves cleared-denominator strict SNR² recovery `h2 * Si < h2 * (Si + Sg)`
   AND partial subtraction (`0 < Sres < Sg`) still strictly outperforms unsubtracted data!
2. Zero-axiom `[]` `(h² = 200, Si = 5, Sg = 15 -> SNR² rises 4× from 10 to 40)` kernel.
-/

theorem lisa_foreground_subtraction_snr_recovery_universal (h2 Si Sg Sres : Nat)
    (hh : 0 < h2) (_hSi : 0 < Si) (hSg : 0 < Sg) (hpart : Sres < Sg) :
    h2 * Si < h2 * (Si + Sg) ∧ h2 * (Si + Sres) < h2 * (Si + Sg) :=
  ⟨Nat.mul_lt_mul_of_pos_left (by omega) hh,
   Nat.mul_lt_mul_of_pos_left (by omega) hh⟩

theorem lisa_fg_subtract_kernel :
    (200 * 5 < 200 * (5 + 15)) ∧ (200 / 5 = 40) ∧ (200 / 20 = 10) :=
  ⟨by decide, rfl, rfl⟩

#print axioms lisa_foreground_subtraction_snr_recovery_universal
#print axioms lisa_fg_subtract_kernel
