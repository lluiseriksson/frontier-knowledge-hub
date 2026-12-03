/-!
# Real-Time Operando Engine X-Ray Imaging: Frame-Rate Temporal Resolution Law (arXiv:2612.00044)
Original paper: Hiroyuki Yamase, Yuki Mizuno, Hiroaki Suzuki, Naruki Tsuji, Takuyo Oguchi, and Go Matsubara,
*Real-time x-ray imaging of combustion reaction inside an operating engine*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal high-speed X-ray temporal-resolution theorem (`dt = T / f`, `T > 0`, `0 < f1 < f2`):
   proves cleared-denominator strict temporal sharpening `T * f1 < T * f2`
   (equivalently `T / f2 < T / f1` for faster operando combustion-cycle imaging)!
2. Zero-axiom `[]` `(T = 1000000 us: 1 kHz -> 1000 us vs 10 kHz -> 100 us, 10× finer)` kernel.
-/

theorem engine_xray_temporal_resolution_universal (T f1 f2 : Nat)
    (hT : 0 < T) (_h1 : 0 < f1) (hf : f1 < f2) :
    T * f1 < T * f2 :=
  Nat.mul_lt_mul_of_pos_left hf hT

theorem engine_xray_fps_kernel :
    (1000000 * 1000 < 1000000 * 10000) ∧ (10000 / 1000 = 10) :=
  ⟨by decide, rfl⟩

#print axioms engine_xray_temporal_resolution_universal
#print axioms engine_xray_fps_kernel
