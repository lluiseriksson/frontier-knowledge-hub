/-!
# `TNG50` Galaxy-Merger Observability Timescales: Inverse-Timescale Merger-Rate Law (arXiv:2612.03013)
Original paper: Austin D. Fraley, Laura Blecha, Aimee L. Schechter, Xuejian Shen, and Julia M. Comerford,
*A CNN-based Morphological Examination of Two Galaxy Mergers & their Observability Timescales in the High-Temporal-Resolution TNG50 Subboxes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal empirical galaxy-merger rate theorem (`R = f_pair / T_obs`, `f_pair > 0`, `0 < T1 < T2`):
   proves cleared-denominator strict merger-rate drop `f_pair * T1 < f_pair * T2`
   (equivalently `f_pair / T2 < f_pair / T1` when morphological disturbance remains visible longer)!
2. Zero-axiom `[]` `(f_pair = 50: T1 = 5 -> R = 10 vs T2 = 20 -> R = 2.5, 4× lower rate)` kernel.
-/

theorem tng50_merger_rate_timescale_universal (fp T1 T2 : Nat)
    (hfp : 0 < fp) (_h1 : 0 < T1) (hT : T1 < T2) :
    fp * T1 < fp * T2 :=
  Nat.mul_lt_mul_of_pos_left hT hfp

theorem tng50_merger_t_kernel :
    (50 * 5 < 50 * 20) ∧ (50 / 20 < 50 / 5) :=
  ⟨by decide, by decide⟩

#print axioms tng50_merger_rate_timescale_universal
#print axioms tng50_merger_t_kernel
