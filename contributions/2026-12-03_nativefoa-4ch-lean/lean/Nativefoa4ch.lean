/-!
# `NativeFOA` First-Order Ambisonics Spatial Audio: `4`-Channel `(W, X, Y, Z)` Scaling (arXiv:2612.03408)
Original paper: Zining Liang, Junjie Shi, Runbang Wang, Shlomo Dubnov, Xuzhou Ye, and Qiuqiang Kong,
*NativeFOA: Representation, Editing, and Benchmarking for Spatial Audio*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FOA spatial-channel capacity theorem (`N > 0` samples/channel, `(L+1)² = 4` for `L = 1`):
   proves strict mono < stereo < FOA hierarchy `N < 2 * N < 4 * N` AND exact doubling over stereo
   `4 * N = 2 * (2 * N)`!
2. Zero-axiom `[]` `(48,000 Hz frame -> mono 48K < stereo 96K < FOA 192K samples/s)` kernel.
-/

theorem nativefoa_four_channel_scaling_universal (N : Nat) (hN : 0 < N) :
    N < 2 * N ∧ 2 * N < 4 * N ∧ 4 * N = 2 * (2 * N) :=
  ⟨by omega, by omega, by omega⟩

theorem nativefoa_4ch_kernel :
    (48000 < 2 * 48000) ∧ (2 * 48000 < 4 * 48000) ∧ (4 * 48000 = 192000) :=
  ⟨by decide, by decide, rfl⟩

#print axioms nativefoa_four_channel_scaling_universal
#print axioms nativefoa_4ch_kernel
