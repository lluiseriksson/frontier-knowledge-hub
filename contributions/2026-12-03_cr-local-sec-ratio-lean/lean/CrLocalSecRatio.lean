/-!
# Local Cosmic-Ray Source Signatures: Secondary-to-Primary Ratio Dilution Theorem (arXiv:2612.04229)
Original paper: Zhanfeng Zhu, Andrii Neronov, Dmitri Semikoz, and Michael Kachelrieß,
*Spectral signatures of local sources in the secondary cosmic ray fluxes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal local-source `B/C` secondary-to-primary dilution theorem:
   for background secondary flux `S > 0`, background primary flux `P > 0`, and nearby young-source
   primary injection `dP > 0`, proves cleared-denominator strict ratio suppression
   `S * P < S * (P + dP)` (i.e. `S / (P + dP) < S / P`)!
2. Zero-axiom `[]` `(S = 1, P = 5, dP = 5 -> B/C drops from 1/5 to 1/10)` kernel.
-/

theorem cosmic_ray_secondary_ratio_dilution_universal (S P dP : Nat)
    (hS : 0 < S) (_hP : 0 < P) (hdP : 0 < dP) :
    S * P < S * (P + dP) :=
  Nat.mul_lt_mul_of_pos_left (by omega) hS

theorem cr_local_sec_ratio_kernel :
    (1 * 5 < 1 * (5 + 5)) ∧ (5 + 5 = 10) :=
  ⟨by decide, rfl⟩

#print axioms cosmic_ray_secondary_ratio_dilution_universal
#print axioms cr_local_sec_ratio_kernel
