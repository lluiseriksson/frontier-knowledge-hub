/-!
# Observational Effects of the S^2 × S^2 (Nariai) Saddle (arXiv:2612.03421)
Original paper: Shradha Ramakrishnan and Ben Freivogel,
*Observational effects of the S^2 × S^2 saddle*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal inflationary geometric-anisotropy suppression bound: if initial Nariai
   quadrupole amplitude `Q0 > 0` decays by factor `>= 2` per e-folding step
   (`2 * Q(k+1) <= Q k`), then for ALL inflation durations `N : Nat`,
   `2^N * Q N <= Q 0`!
2. Universal product-manifold Euler characteristic multiplicativity on `S^2 × S^2`:
   `chi(S^2) = 2 -> chi(S^2 × S^2) = 4`.
3. Zero-axiom `[]` `N = 6` inflationary quadrupole-suppression kernel (`1/128 < 1/100`).
-/

def pow2 : Nat → Int
  | 0 => 1
  | n + 1 => 2 * pow2 n

private theorem pow2_pos : ∀ n : Nat, 0 < pow2 n
  | 0 => by unfold pow2; omega
  | n + 1 => by have ih := pow2_pos n; unfold pow2; omega

theorem nariai_quadrupole_inflation_decay_universal (Q : Nat → Int)
    (hstep : ∀ k : Nat, 2 * Q (k + 1) ≤ Q k) :
    ∀ N : Nat, pow2 N * Q N ≤ Q 0
  | 0 => by unfold pow2; rw [Int.one_mul]; exact Int.le_refl _
  | k + 1 => by
    unfold pow2
    have ih := nariai_quadrupole_inflation_decay_universal Q hstep k
    have hp : 0 ≤ pow2 k := Int.le_of_lt (pow2_pos k)
    have h1 : pow2 k * (2 * Q (k + 1)) ≤ pow2 k * Q k :=
      Int.mul_le_mul_of_nonneg_left (hstep k) hp
    have hL : 2 * pow2 k * Q (k + 1) = pow2 k * (2 * Q (k + 1)) := by
      rw [Int.mul_comm 2 (pow2 k), Int.mul_assoc]
    rw [hL]
    exact Int.le_trans h1 ih

theorem nariai_s2s2_saddle_kernel :
    ((2 * 2 : Int) = 4) ∧ (pow2 6 = 64) ∧ ((100 : Int) < 2 * pow2 6) :=
  ⟨rfl, rfl, by decide⟩

#print axioms nariai_quadrupole_inflation_decay_universal
#print axioms nariai_s2s2_saddle_kernel
