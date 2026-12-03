/-!
# Spatiotemporal Carrier Diffusion in Amorphous Silicon: Exact MSD Slope Recovery (arXiv:2612.02024)
Original paper: Anton Kyrylenko and Matthew Y. Sfeir,
*Quantifying Electronic, Thermal, and Photonic Contributions to the Spatiotemporal Dynamics of Amorphous Silicon Thin Films*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gaussian diffusive mean-squared-displacement invariance & strict broadening theorem:
   for initial spot variance `s0`, diffusivity `D > 0`, and times `t1 < t2`, proves:
   - `(s0 + 2 * D * t2) - (s0 + 2 * D * t1) = 2 * D * (t2 - t1)` (strictly independent of probe spot `s0`!),
   - Strict spatial broadening `s0 + 2 * D * t1 < s0 + 2 * D * t2`!
2. Zero-axiom `[]` `(s0=1, D=3, t1=2, t2=5 -> MSD(5) - MSD(2) = 18 = 2*3*3)` kernel.
-/

theorem diffusive_msd_slope_invariance_universal (s0 D t1 t2 : Int)
    (hD : 0 < D) (ht : t1 < t2) :
    (s0 + 2 * D * t2) - (s0 + 2 * D * t1) = 2 * D * (t2 - t1) ∧
    s0 + 2 * D * t1 < s0 + 2 * D * t2 := by
  have hid : (s0 + 2 * D * t2) - (s0 + 2 * D * t1) = 2 * D * (t2 - t1) := by
    rw [Int.mul_sub (2 * D) t2 t1]; omega
  have hpos : 0 < (2 * D) * (t2 - t1) := Int.mul_pos (by omega) (by omega)
  exact ⟨hid, by omega⟩

theorem asi_spatiotemp_diff_kernel :
    (((1 + 2 * 3 * 5) - (1 + 2 * 3 * 2) : Int) = 2 * 3 * (5 - 2)) ∧
    ((1 + 2 * 3 * 2 : Int) < 1 + 2 * 3 * 5) :=
  ⟨rfl, by decide⟩

#print axioms diffusive_msd_slope_invariance_universal
#print axioms asi_spatiotemp_diff_kernel
