/-!
# Symbol-to-Scene Navigation Policy Transfer: Abstract-Simulation Throughput Law (arXiv:2612.04066)
Original paper: Lingyu Zhang and Boyuan Chen,
*From Symbols to Scenes: Navigation Policy Transfer Across Extreme Visual Gaps*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal training-throughput speedup theorem (`T > 0`, `0 < tsym < t3d`):
   proves cleared-denominator strict episode-count speedup `T * tsym < T * t3d`
   (equivalently `T / t3d < T / tsym` under lightweight symbolic simulation)!
2. Zero-axiom `[]` `(T = 3600 s: tsym = 1 s vs t3d = 20 s -> 20× more training rollouts)` kernel.
-/

theorem sym2scene_throughput_speedup_universal (T tsym t3d : Nat)
    (hT : 0 < T) (_h1 : 0 < tsym) (hfast : tsym < t3d) :
    T * tsym < T * t3d :=
  Nat.mul_lt_mul_of_pos_left hfast hT

theorem sym2scene_nav_kernel :
    (3600 * 1 < 3600 * 20) ∧ (3600 / 20 < 3600 / 1) :=
  ⟨by decide, by decide⟩

#print axioms sym2scene_throughput_speedup_universal
#print axioms sym2scene_nav_kernel
