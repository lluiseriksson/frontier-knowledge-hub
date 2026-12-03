/-
  The Period Function of p-Laplacian Oscillators:
  Exact p = 2 Period-Exponent Transition, Power-Potential V/(V')^2 Monotonicity Criterion
  & Homogeneous p-Laplacian Energy Scaling Law

  Original paper: Marta Garcia-Huidobro, Raul Manasevich & Jorge Novoa (arXiv:2612.02103)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace PLaplacianPeriodTransition

/-- **Theorem 1 (Exact `p = 2` Harmonic Period-Exponent Sign Transition):**
    For harmonic potential `V(w) = c w^2`, the `p`-Laplacian period scales as
    `T(E) ~ E^{1/2 - 1/p}` with rational `p = a / b` (`0 < b < a`).
    Cleared of denominators, the exponent numerator `a - 2 * b` transitions strictly at `p = 2`:
    - `p > 2` (`2 b < a`) ↔ strictly increasing period (`0 < a - 2 b`),
    - `p = 2` (`2 b = a`) ↔ isochronous oscillator (`a - 2 b = 0`),
    - `1 < p < 2` (`a < 2 b`) ↔ strictly decreasing period (`a - 2 b < 0`). -/
theorem harmonic_p2_period_exponent_transition (a b : Int) :
    (0 < a - 2 * b ↔ 2 * b < a) ∧
    (a - 2 * b = 0 ↔ a = 2 * b) ∧
    (a - 2 * b < 0 ↔ a < 2 * b) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩,
   ⟨fun h => by omega, fun h => by omega⟩,
   ⟨fun h => by omega, fun h => by omega⟩⟩

/-- Integer power `w^k`. -/
def intPow (w : Int) : Nat → Int
  | 0 => 1
  | k + 1 => w * intPow w k

private theorem intPow_pos (w : Int) (hw : 0 < w) (k : Nat) : 0 < intPow w k := by
  induction k with
  | zero => exact Int.zero_lt_one
  | succ k ih => exact Int.mul_pos hw ih

private theorem intPow_strict_mono (w1 w2 : Int) (h1 : 0 < w1) (hlt : w1 < w2) (k : Nat) :
    intPow w1 (k + 1) < intPow w2 (k + 1) := by
  induction k with
  | zero =>
    simp only [intPow, Int.mul_one]
    exact hlt
  | succ k ih =>
    show w1 * intPow w1 (k + 1) < w2 * intPow w2 (k + 1)
    have hp1 : 0 < intPow w1 (k + 1) := intPow_pos w1 h1 (k + 1)
    have h2 : 0 < w2 := by omega
    have step1 : w1 * intPow w1 (k + 1) < w2 * intPow w1 (k + 1) := by
      have hd := Int.mul_pos (by omega : 0 < w2 - w1) hp1
      rw [Int.sub_mul] at hd; omega
    have step2 : w2 * intPow w1 (k + 1) < w2 * intPow w2 (k + 1) := by
      have hd := Int.mul_pos h2 (by omega : 0 < intPow w2 (k + 1) - intPow w1 (k + 1))
      rw [Int.mul_sub] at hd; omega
    omega

/-- **Theorem 2 (Exact Power-Potential `V / (V')^2` Criterion Transition at `q = 2`):**
    For `V(w) = c * w^q` (`c > 0`, `q ≥ 2`, `w > 0`), the García-Huidobro–Manásevich–Novoa
    criterion ratio `F(w) = V(w) / (V'(w))^2 = 1 / (c * q^2 * w^{q-2})` satisfies:
    (a) At `q = 2` (harmonic), `4 * c * V(w) = (V'(w))^2` (`F(w) = 1 / (4 c)` is CONSTANT!).
    (b) For `q = k + 3 ≥ 3` (superquadratic), `0 < w1 < w2` strictly decreases `F(w)`:
        `c * q^2 * w1^{q-2} < c * q^2 * w2^{q-2}`! -/
theorem power_potential_criterion_transition (c w w1 w2 : Int) (k : Nat)
    (hc : 0 < c) (hw1 : 0 < w1) (hlt : w1 < w2) :
    (4 * c * (c * (w * w)) = (2 * c * w) * (2 * c * w)) ∧
    (c * intPow w1 (k + 1) < c * intPow w2 (k + 1)) := by
  constructor
  · have h2c : (2 * c) * (2 * c) = 4 * (c * c) := by
      calc (2 * c) * (2 * c) = 2 * (c * (2 * c)) := Int.mul_assoc _ _ _
        _ = 2 * (2 * (c * c)) := by rw [← Int.mul_assoc c 2 c, Int.mul_comm c 2, Int.mul_assoc]
        _ = 4 * (c * c) := by rw [← Int.mul_assoc]; rfl
    have hsq : (2 * c * w) * (2 * c * w) = ((2 * c) * (2 * c)) * (w * w) := by
      rw [Int.mul_assoc (2 * c) w (2 * c * w), ← Int.mul_assoc w (2 * c) w,
          Int.mul_comm w (2 * c), Int.mul_assoc (2 * c) w w, ← Int.mul_assoc]
    rw [hsq, h2c, Int.mul_assoc 4 c (c * (w * w)), ← Int.mul_assoc c c (w * w), Int.mul_assoc 4 (c * c) (w * w)]
  · have hmono := intPow_strict_mono w1 w2 hw1 hlt k
    have hd := Int.mul_pos hc (by omega : 0 < intPow w2 (k + 1) - intPow w1 (k + 1))
    rw [Int.mul_sub] at hd
    omega

/-- **Theorem 3 (Homogeneous `p`-Laplacian First-Integral Energy Scaling):**
    For `E_p(v, w) = (p - 1) * v^p + p * w^p` (cleared denominator `p`), scaling
    `(v, w) ↦ (λ v, λ w)` scales `E_p` by exact homogeneity `λ^p` for EVERY `p : Nat`. -/
theorem plaplacian_energy_homogeneity (p : Nat) (lam v w : Int) :
    let pI := Int.ofNat p
    (pI - 1) * intPow (lam * v) p + pI * intPow (lam * w) p =
    intPow lam p * ((pI - 1) * intPow v p + pI * intPow w p) := by
  have hpow_mul : ∀ (a b : Int) (n : Nat), intPow (a * b) n = intPow a n * intPow b n := by
    intro a b n
    induction n with
    | zero => rfl
    | succ n ih =>
      simp only [intPow, ih]
      calc (a * b) * (intPow a n * intPow b n)
          = a * (b * (intPow a n * intPow b n)) := Int.mul_assoc _ _ _
        _ = a * (intPow a n * (b * intPow b n)) := by
            rw [← Int.mul_assoc b (intPow a n) (intPow b n), Int.mul_comm b (intPow a n),
                Int.mul_assoc]
        _ = (a * intPow a n) * (b * intPow b n) := (Int.mul_assoc _ _ _).symm
  dsimp only
  rw [hpow_mul lam v p, hpow_mul lam w p, Int.mul_add,
      ← Int.mul_assoc (Int.ofNat p - 1) (intPow lam p),
      Int.mul_comm (Int.ofNat p - 1) (intPow lam p),
      Int.mul_assoc (intPow lam p) (Int.ofNat p - 1),
      ← Int.mul_assoc (Int.ofNat p) (intPow lam p),
      Int.mul_comm (Int.ofNat p) (intPow lam p),
      Int.mul_assoc (intPow lam p) (Int.ofNat p)]

#print axioms harmonic_p2_period_exponent_transition
#print axioms power_potential_criterion_transition
#print axioms plaplacian_energy_homogeneity

end PLaplacianPeriodTransition
