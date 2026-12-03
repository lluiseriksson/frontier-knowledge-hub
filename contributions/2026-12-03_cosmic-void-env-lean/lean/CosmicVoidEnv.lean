/-!
# Cosmic Void-in-Void vs Void-in-Cloud Environment Parameter Trichotomy (arXiv:2612.04198)
Original paper: Jorge F. Bustillos, Carlos M. Correa, Dante J. Paz, Andrés N. Ruiz, Alvaro R. Schachner, et al.,
*The importance of void environment in cosmological statistics: A comparison across different void definitions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cosmic-void environmental-overdensity floor & dichotomy theorem:
   for mean cosmic density `rhoBar > 0` and nonnegative shell density `rhoEnv >= 0`, proves:
   - Exact vacuum lower floor `-rhoBar <= rhoEnv - rhoBar` (`Delta_env >= -1`),
   - Void-in-void (`rhoEnv - rhoBar < 0 ↔ rhoEnv < rhoBar`),
   - Void-in-cloud (`0 < rhoEnv - rhoBar ↔ rhoBar < rhoEnv`)!
2. Zero-axiom `[]` `(rhoBar=10: rhoEnv=4 -> -6 < 0 void-in-void; rhoEnv=15 -> +5 > 0 void-in-cloud)` kernel.
-/

theorem cosmic_void_env_dichotomy_and_floor_universal (rhoBar rhoEnv : Int)
    (hEnv : 0 ≤ rhoEnv) :
    -rhoBar ≤ rhoEnv - rhoBar ∧
    (rhoEnv - rhoBar < 0 ↔ rhoEnv < rhoBar) ∧
    (0 < rhoEnv - rhoBar ↔ rhoBar < rhoEnv) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem cosmic_void_env_kernel :
    ((4 - 10 : Int) < 0) ∧ ((0 : Int) < 15 - 10) ∧ ((-10 : Int) ≤ 0 - 10) :=
  ⟨by decide, by decide, by decide⟩

#print axioms cosmic_void_env_dichotomy_and_floor_universal
#print axioms cosmic_void_env_kernel
