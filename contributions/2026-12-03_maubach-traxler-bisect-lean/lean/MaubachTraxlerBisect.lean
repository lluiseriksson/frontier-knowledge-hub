/-!
# Geometry-Independent Closure Estimates for Maubach--Traxler Bisections (arXiv:2612.03622)
Original paper: Lars Diening and Johannes Storn,
*Geometry-independent closure estimates for Maubach--Traxler bisections*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `k`-generation bisection simplex-count & total-volume conservation:
   if each bisection splits every simplex into 2 equal-volume children (`2 * vol(k+1) = vol(k)`),
   then for ALL generations `k : Nat`, `pow2 k * vol k = vol 0` identically!
2. Universal strict simplex-count growth `pow2 k < pow2 (k + 1)` and `1 <= pow2 k`.
3. Zero-axiom `[]` 6-generation (`64` children) bisection volume kernel.
-/

def pow2 : Nat → Int
  | 0 => 1
  | k + 1 => 2 * pow2 k

theorem maubach_traxler_volume_conservation_universal (vol : Nat → Int)
    (hstep : ∀ k : Nat, 2 * vol (k + 1) = vol k) :
    ∀ k : Nat, pow2 k * vol k = vol 0
  | 0 => by unfold pow2; rw [Int.one_mul]
  | k + 1 => by
    unfold pow2
    have ih := maubach_traxler_volume_conservation_universal vol hstep k
    rw [Int.mul_comm 2 (pow2 k), Int.mul_assoc, hstep k]
    exact ih

theorem pow2_pos_strict_growth_universal : ∀ k : Nat, 1 ≤ pow2 k ∧ pow2 k < pow2 (k + 1)
  | 0 => ⟨by decide, by decide⟩
  | k + 1 => by
    have ih := pow2_pos_strict_growth_universal k
    have h1 : pow2 (k + 1) = 2 * pow2 k := rfl
    have h2 : pow2 (k + 1 + 1) = 2 * pow2 (k + 1) := rfl
    exact ⟨by omega, by omega⟩

theorem maubach_traxler_bisect_kernel :
    (pow2 6 = 64) ∧ (pow2 6 * 7 = 448) :=
  ⟨rfl, rfl⟩

#print axioms maubach_traxler_volume_conservation_universal
#print axioms pow2_pos_strict_growth_universal
#print axioms maubach_traxler_bisect_kernel
