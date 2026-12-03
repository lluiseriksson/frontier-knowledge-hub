/-!
# `IPTCD` In-Pixel Temporal Change-Detection CMOS Sensor: Bandwidth-Savings Partition (arXiv:2612.04238)
Original paper: Md Rahatul Islam Udoy, Cagan Ikikardes, Sumeet Kumar Gupta, Deep Jariwala, and Ahmedullah Aziz,
*IPTCD: A CMOS Image Sensor Architecture for In-Pixel Temporal Change Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal in-pixel change-detection readout-reduction theorem (`Nchg + Nstat = Npix`):
   for positive bits-per-pixel `b > 0` and nonzero static scene background `0 < Nstat`, proves
   strictly lower readout traffic `Nchg * b < Npix * b` AND exact saved data movement
   `Npix * b - Nchg * b = Nstat * b`!
2. Zero-axiom `[]` `(Npix = 10000, Nchg = 500, Nstat = 9500, b = 8 -> 4000 < 80000, 95% saved)` kernel.
-/

theorem iptcd_inpixel_bandwidth_savings_universal (Nchg Nstat Npix b : Nat)
    (hb : 0 < b) (hpart : Nchg + Nstat = Npix) (hstat : 0 < Nstat) :
    Nchg * b < Npix * b ∧ Npix * b - Nchg * b = Nstat * b := by
  have hlt : Nchg < Npix := by omega
  have hsub : Npix - Nchg = Nstat := by omega
  have heq : Npix * b - Nchg * b = (Npix - Nchg) * b := (Nat.mul_sub_right_distrib Npix Nchg b).symm
  rw [hsub] at heq
  exact ⟨Nat.mul_lt_mul_of_pos_right hlt hb, heq⟩

theorem iptcd_cmos_change_kernel :
    (500 * 8 < 10000 * 8) ∧ (10000 * 8 - 500 * 8 = 9500 * 8) :=
  ⟨by decide, rfl⟩

#print axioms iptcd_inpixel_bandwidth_savings_universal
#print axioms iptcd_cmos_change_kernel
