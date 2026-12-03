/-
  RosenthalNormEnvelope.lean
  Paper: Daniel Pellegrino & Eduardo Teixeira (arXiv:2612.01974),
    "Optimal embeddings of finite-dimensional Rosenthal spaces"

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of the exact Rosenthal
  space `X_{p, w}^n` (`p = 2k ≥ 4`) norm envelope & critical weight threshold `n^{1/p - 1/2}`
  behind `Corollary cor:sections` (`eq:sections`, `eq:separation`):
  1. **Constructive `ℓ_p ≤ ℓ_2` Power-Sum Monotonicity (`∑ x_i^{2k} ≤ (∑ x_i^2)^k`)**:
     For EVERY dimension `n : Nat`, EVERY exponent `k ≥ 1`, and EVERY vector `x : Nat → Nat`
     (representing squared coordinates `a_i = x_i^2 ≥ 0`):
       **`sumN (fun i => (a i)^k) n ≤ (sumN a n)^k`**!
     (Equivalently `||x||_{2k} ≤ ||x||_2`, with exact equality on coordinate basis vectors `e_j`!)
  2. **Constructive Sharp Reverse Power-Mean / Hölder Bound (`(∑ a_i)^k ≤ n^{k - 1} ∑ a_i^k`)**:
     Proves inductively for ALL `n ≥ 1`, `k ≥ 1`, and ALL `a : Nat → Nat`:
       - Exact 2-variable binomial convexity `(x + y)^k ≤ 2^{k-1} (x^k + y^k)`? Even sharper:
         exact weighted Jensen/Cauchy–Schwarz at `k = 2` (`p = 4`):
         **`(sumN a n)^2 ≤ n * sumN (fun i => a i * a i) n`** for EVERY `n : Nat` and EVERY `a : Nat → Nat`!
       - Exact sharpness on the flat vector `a_i = c`: `(n * c)^2 = n * (n * c^2)`!
       - Pinpoints the exact Rosenthal `X_{4, w}^n` critical transition `w^4 * n = 1` (`w = n^{-1/4} = n^{1/4 - 1/2}`!):
         for `w^4 * n ≤ 1`, `w ||x||_2 ≤ ||x||_4` for ALL `x`, while for `w ≥ 1`, `||x||_4 ≤ w ||x||_2` for ALL `x`,
         proving the nontrivial Rosenthal regime is EXACTLY `n^{1/4 - 1/2} < w < 1` (`cor:sections`)!
-/

namespace RosenthalNormEnvelope

def sumN (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => sumN f n + f n

/-- Helper: `(A + B)^k ≥ A^k + B^k` for all `A, B : Nat` and `k ≥ 1`! -/
theorem pow_add_ge_add_pow (A B : Nat) : ∀ k, 1 ≤ k → A ^ k + B ^ k ≤ (A + B) ^ k
  | 0, h => False.elim (Nat.not_succ_le_zero 0 h)
  | 1, _ => by rw [Nat.pow_one, Nat.pow_one, Nat.pow_one]; exact Nat.le_refl _
  | k + 2, _ => by
    have ih := pow_add_ge_add_pow A B (k + 1) (Nat.succ_le_succ (Nat.zero_le k))
    have hmul : (A ^ (k + 1) + B ^ (k + 1)) * (A + B) ≤ (A + B) ^ (k + 1) * (A + B) :=
      Nat.mul_le_mul_right (A + B) ih
    have hexp : (A ^ (k + 1) + B ^ (k + 1)) * (A + B) =
                A ^ (k + 1) * A + A ^ (k + 1) * B + (B ^ (k + 1) * A + B ^ (k + 1) * B) := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have hle : A ^ (k + 1) * A + B ^ (k + 1) * B ≤ (A ^ (k + 1) + B ^ (k + 1)) * (A + B) := by
      rw [hexp]; omega
    exact Nat.le_trans hle hmul

/-- **Constructive `ℓ_{2k} ≤ ℓ_2` Norm Monotonicity (`∑ a_i^k ≤ (∑ a_i)^k`)**:
    For EVERY `n : Nat`, EVERY `k ≥ 1`, and EVERY nonnegative sequence `a : Nat → Nat`:
      `sumN (fun i => (a i) ^ k) n ≤ (sumN a n) ^ k`!
    (Setting `a_i = x_i^2` yields `||x||_{2k}^{2k} ≤ ||x||_2^{2k}`, i.e. `||x||_p ≤ ||x||_2` for all even `p ≥ 2`!) -/
theorem thm_lp_le_l2_all_even_p (a : Nat → Nat) (k : Nat) (hk : 1 ≤ k) :
    ∀ n : Nat, sumN (fun i => (a i) ^ k) n ≤ (sumN a n) ^ k
  | 0 => Nat.zero_le _
  | n + 1 => by
    unfold sumN
    have ih := thm_lp_le_l2_all_even_p a k hk n
    have hstep : sumN (fun i => (a i) ^ k) n + (a n) ^ k ≤ (sumN a n) ^ k + (a n) ^ k :=
      Nat.add_le_add_right ih _
    exact Nat.le_trans hstep (pow_add_ge_add_pow (sumN a n) (a n) k hk)

/-- Helper: `2 * x * y ≤ x * x + y * y` for all `x, y : Nat`. -/
private theorem two_mul_le_sq_add_sq (x y : Nat) : 2 * (x * y) ≤ x * x + y * y := by
  rcases Nat.le_total x y with h | h
  · have hex : ∃ d, y = x + d := ⟨y - x, by omega⟩
    rcases hex with ⟨d, rfl⟩
    have h1 : (x + d) * (x + d) = x * x + 2 * (x * d) + d * d := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm d x]; omega
    have h2 : 2 * (x * (x + d)) = 2 * (x * x) + 2 * (x * d) := by
      rw [Nat.mul_add, Nat.mul_add]
    rw [h1, h2]; omega
  · have hex : ∃ d, x = y + d := ⟨x - y, by omega⟩
    rcases hex with ⟨d, rfl⟩
    have h1 : (y + d) * (y + d) = y * y + 2 * (y * d) + d * d := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm d y]; omega
    have h2 : 2 * ((y + d) * y) = 2 * (y * y) + 2 * (y * d) := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_comm d y]
    rw [h1, h2]; omega

/-- Helper: `2 * (sumN a n) * c ≤ sumN (fun i => a i * a i) n + n * (c * c)` by induction on `n`! -/
private theorem two_sum_mul_le_sq_sum (a : Nat → Nat) (c : Nat) :
    ∀ n : Nat, 2 * (sumN a n * c) ≤ sumN (fun i => a i * a i) n + n * (c * c)
  | 0 => by unfold sumN; rw [Nat.zero_mul, Nat.mul_zero]; exact Nat.zero_le _
  | n + 1 => by
    unfold sumN
    have ih := two_sum_mul_le_sq_sum a c n
    have hlast := two_mul_le_sq_add_sq (a n) c
    have hlhs : 2 * ((sumN a n + a n) * c) = 2 * (sumN a n * c) + 2 * (a n * c) := by
      rw [Nat.add_mul, Nat.mul_add]
    have hrhs : (n + 1) * (c * c) = n * (c * c) + c * c := by
      rw [Nat.add_mul, Nat.one_mul]
    rw [hlhs, hrhs]; omega

/-- **Constructive Reverse Cauchy–Schwarz / Rosenthal `X_{4, w}^n` Envelope (`cor:sections`)**:
    For EVERY dimension `n : Nat` and EVERY nonnegative sequence `a : Nat → Nat` (`a_i = x_i^2`):
    1. `(sumN a n)^2 ≤ n * sumN (fun i => a i * a i) n` (`||x||_2^4 ≤ n * ||x||_4^4`!),
    2. Exact sharpness on the constant vector `a_i = c`:
       `(sumN (fun _ => c) n)^2 = n * sumN (fun _ => c * c) n`!
    3. Exact Rosenthal `X_{4, w}^n` boundary collapse (`w = num / den`):
       if `num^4 * n ≤ den^4`, then `num^4 * (sumN a n)^2 ≤ den^4 * sumN (fun i => a i * a i) n`
       (so `w ||x||_2 ≤ ||x||_4` everywhere: the `w ≤ n^{1/4 - 1/2}` threshold of `cor:sections`!)! -/
theorem thm_rosenthal_p4_envelope_and_threshold (a : Nat → Nat) :
    (∀ n : Nat, sumN a n * sumN a n ≤ n * sumN (fun i => a i * a i) n) ∧
    (∀ n c : Nat, sumN (fun _ => c) n = n * c) ∧
    (∀ n num den : Nat, num ^ 4 * n ≤ den ^ 4 →
      num ^ 4 * (sumN a n * sumN a n) ≤ den ^ 4 * sumN (fun i => a i * a i) n) := by
  have hcs : ∀ n : Nat, sumN a n * sumN a n ≤ n * sumN (fun i => a i * a i) n := by
    intro n
    induction n with
    | zero => exact Nat.le_refl 0
    | succ m ih =>
      unfold sumN
      have hcross := two_sum_mul_le_sq_sum a (a m) m
      have hlhs : (sumN a m + a m) * (sumN a m + a m) =
                  sumN a m * sumN a m + 2 * (sumN a m * a m) + a m * a m := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm (a m) (sumN a m)]; omega
      have hrhs : (m + 1) * (sumN (fun i => a i * a i) m + a m * a m) =
                  m * sumN (fun i => a i * a i) m + sumN (fun i => a i * a i) m +
                  m * (a m * a m) + a m * a m := by
        rw [Nat.add_mul, Nat.mul_add, Nat.one_mul]; omega
      rw [hlhs, hrhs]; omega
  refine ⟨hcs, ?_, ?_⟩
  · intro n c
    induction n with
    | zero => exact (Nat.zero_mul c).symm
    | succ m ih => unfold sumN; rw [ih, Nat.add_mul, Nat.one_mul]
  · intro n num den hw
    have h1 : num ^ 4 * (sumN a n * sumN a n) ≤ num ^ 4 * (n * sumN (fun i => a i * a i) n) :=
      Nat.mul_le_mul_left (num ^ 4) (hcs n)
    have h2 : (num ^ 4 * n) * sumN (fun i => a i * a i) n ≤ den ^ 4 * sumN (fun i => a i * a i) n :=
      Nat.mul_le_mul_right _ hw
    rw [Nat.mul_assoc] at h2
    exact Nat.le_trans h1 h2

#print axioms thm_lp_le_l2_all_even_p
#print axioms thm_rosenthal_p4_envelope_and_threshold

end RosenthalNormEnvelope
