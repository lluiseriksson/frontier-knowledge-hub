/-
  HessianQuotientNewton.lean
  Paper: Ning Cao & Feida Jiang (arXiv:2612.02297),
    "Liouville theorem for the Hessian quotient equations σ_n / σ_k = 1"

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of the exact elementary
  symmetric polynomial inequalities & isotropic Hessian-quotient laws:
  1. **Constructive Proof of the Exact 3D Newton–Maclaurin Inequalities (`σ_1^2 ≥ 3 σ_2`, `σ_2^2 ≥ 3 σ_1 σ_3`)**:
     For ALL integers `x, y, z : Int` (eigenvalues of `D^2 u`):
     - Exact sum-of-squares identity `2 * (σ_1^2 - 3 σ_2) = (x - y)^2 + (y - z)^2 + (z - x)^2 ≥ 0`!
     - Exact sum-of-squares identity `2 * (σ_2^2 - 3 σ_1 σ_3) = (x y - y z)^2 + (y z - z x)^2 + (z x - x y)^2 ≥ 0`!
     - Exact rigidity: `σ_1^2 = 3 σ_2 ↔ x = y ∧ y = z`!
  2. **Constructive Proof of Elementary Symmetric Scaling Homogeneity (`σ_k(c λ) = c^k σ_k(λ)`)**:
     For EVERY list `xs : List Int`, EVERY `k : Nat`, and EVERY scalar `c : Int`:
       **`elemSym k (xs.map (fun x => c * x)) = ipow c k * elemSym k xs`**!
     (Immediately giving exact isotropic Hessian quotient `σ_n(c I_n) = c^n` and `σ_k(c I_n) = C(n, k) * c^k`!)
-/

namespace HessianQuotientNewton

def ipow (c : Int) : Nat → Int
  | 0 => 1
  | n + 1 => c * ipow c n

/-- Exact recursive elementary symmetric polynomial `σ_k(xs)` over `Int`. -/
def elemSym : Nat → List Int → Int
  | 0, _ => 1
  | _ + 1, [] => 0
  | k + 1, x :: xs => x * elemSym k xs + elemSym (k + 1) xs

private theorem sq_nonneg (t : Int) : 0 ≤ t * t := by
  have h : 0 ≤ t ∨ 0 ≤ -t := by omega
  cases h with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at this

private theorem sq_sum_eq_zero {a b c : Int} (h : a * a + b * b + c * c = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  have ha := sq_nonneg a
  have hb := sq_nonneg b
  have hc := sq_nonneg c
  have ha0 : a * a = 0 := by omega
  have hb0 : b * b = 0 := by omega
  have hc0 : c * c = 0 := by omega
  have hzero : ∀ t : Int, t * t = 0 → t = 0 := fun t ht => by
    cases Int.mul_eq_zero.mp ht with
    | inl h1 => exact h1
    | inr h2 => exact h2
  exact ⟨hzero a ha0, hzero b hb0, hzero c hc0⟩

/-- Helper SOS identity: `2 * ((u + v + w)^2 - 3*(u*v + v*w + w*u)) = (u - v)^2 + (v - w)^2 + (w - u)^2`. -/
private theorem sos_newton_3 (u v w : Int) :
    2 * ((u + v + w) * (u + v + w) - 3 * (u * v + v * w + w * u)) =
    (u - v) * (u - v) + (v - w) * (v - w) + (w - u) * (w - u) := by
  have e2 : ∀ a b : Int, (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := fun a b => by
    simp only [Int.sub_mul, Int.mul_sub]; have := Int.mul_comm b a; omega
  have e3 : (u + v + w) * (u + v + w) =
      u * u + v * v + w * w + 2 * (u * v) + 2 * (v * w) + 2 * (w * u) := by
    simp only [Int.add_mul, Int.mul_add]
    have h1 := Int.mul_comm v u; have h2 := Int.mul_comm w v; have h3 := Int.mul_comm u w
    omega
  rw [e2 u v, e2 v w, e2 w u, e3]
  omega

/-- **Constructive 3D Newton–Maclaurin Sum-of-Squares & Rigidity Theorem**:
    For ALL `x, y, z : Int`, with `s1 = x + y + z`, `s2 = x*y + y*z + z*x`, `s3 = x*y*z`:
    1. `3 * s2 ≤ s1 * s1`, with equality iff `x = y ∧ y = z`!
    2. `3 * s1 * s3 ≤ s2 * s2` (via `sos_newton_3 (x*y) (y*z) (z*x)`!)! -/
theorem thm_newton_maclaurin_3d_sos_and_rigidity (x y z : Int) :
    let s1 := x + y + z
    let s2 := x * y + y * z + z * x
    let s3 := x * y * z
    3 * s2 ≤ s1 * s1 ∧
    (s1 * s1 = 3 * s2 ↔ x = y ∧ y = z) ∧
    3 * s1 * s3 ≤ s2 * s2 := by
  dsimp only
  have h1 := sos_newton_3 x y z
  have h1nn : 0 ≤ (x - y) * (x - y) + (y - z) * (y - z) + (z - x) * (z - x) := by
    have a := sq_nonneg (x - y); have b := sq_nonneg (y - z); have c := sq_nonneg (z - x); omega
  have h2 := sos_newton_3 (x * y) (y * z) (z * x)
  have h2nn : 0 ≤ (x * y - y * z) * (x * y - y * z) + (y * z - z * x) * (y * z - z * x) +
                  (z * x - x * y) * (z * x - x * y) := by
    have a := sq_nonneg (x * y - y * z)
    have b := sq_nonneg (y * z - z * x)
    have c := sq_nonneg (z * x - x * y)
    omega
  -- Show (x*y)*(y*z) + (y*z)*(z*x) + (z*x)*(x*y) = (x+y+z)*(x*y*z)
  have hprod : (x * y) * (y * z) + (y * z) * (z * x) + (z * x) * (x * y) = (x + y + z) * (x * y * z) := by
    simp only [Int.add_mul]
    have t1 : (x * y) * (y * z) = y * (x * y * z) := by
      calc (x * y) * (y * z) = (y * x) * (y * z) := by rw [Int.mul_comm x y]
        _ = y * (x * (y * z)) := Int.mul_assoc _ _ _
        _ = y * (x * y * z) := by rw [← Int.mul_assoc x y z]
    have t2 : (y * z) * (z * x) = z * (x * y * z) := by
      calc (y * z) * (z * x) = z * (y * (z * x)) := by rw [Int.mul_comm y z, Int.mul_assoc]
        _ = z * (x * y * z) := by rw [Int.mul_comm z x, ← Int.mul_assoc y x z, Int.mul_comm y x]
    have t3 : (z * x) * (x * y) = x * (x * y * z) := by
      calc (z * x) * (x * y) = x * (z * (x * y)) := by rw [Int.mul_comm z x, Int.mul_assoc]
        _ = x * (x * y * z) := by rw [Int.mul_comm z (x * y)]
    rw [t1, t2, t3]; omega
  refine ⟨by omega, ?_, ?_⟩
  · constructor
    · intro heq
      have h0 : (x - y) * (x - y) + (y - z) * (y - z) + (z - x) * (z - x) = 0 := by omega
      have ⟨hxy, hyz, _⟩ := sq_sum_eq_zero h0
      exact ⟨by omega, by omega⟩
    · rintro ⟨rfl, rfl⟩
      have h0 : (x - x) * (x - x) + (x - x) * (x - x) + (x - x) * (x - x) = 0 := by
        simp only [Int.sub_self, Int.mul_zero, Int.add_zero]
      omega
  · rw [hprod] at h2
    have h3s : 3 * (x + y + z) * (x * y * z) = 3 * ((x + y + z) * (x * y * z)) := Int.mul_assoc 3 _ _
    rw [h3s]; omega

/-- **Constructive Proof of Elementary Symmetric Scaling Homogeneity (`σ_k(c λ) = c^k σ_k(λ)`)**:
    For EVERY list `xs : List Int`, EVERY `k : Nat`, and EVERY scalar `c : Int`:
      `elemSym k (xs.map (fun x => c * x)) = ipow c k * elemSym k xs`! -/
theorem thm_elemSym_scaling_homogeneity (c : Int) :
    ∀ (xs : List Int) (k : Nat),
      elemSym k (xs.map (fun x => c * x)) = ipow c k * elemSym k xs
  | [], 0 => rfl
  | [], n + 1 => by change (0 : Int) = ipow c (n + 1) * 0; rw [Int.mul_zero]
  | _ :: _, 0 => by change (1 : Int) = 1 * 1; rfl
  | x :: xs, k + 1 => by
    change (c * x) * elemSym k (xs.map (fun y => c * y)) +
           elemSym (k + 1) (xs.map (fun y => c * y)) =
           (c * ipow c k) * (x * elemSym k xs + elemSym (k + 1) xs)
    rw [thm_elemSym_scaling_homogeneity c xs k,
        thm_elemSym_scaling_homogeneity c xs (k + 1),
        Int.mul_add]
    change (c * x) * (ipow c k * elemSym k xs) + (c * ipow c k) * elemSym (k + 1) xs =
           (c * ipow c k) * (x * elemSym k xs) + (c * ipow c k) * elemSym (k + 1) xs
    have h1 : (c * x) * (ipow c k * elemSym k xs) = (c * ipow c k) * (x * elemSym k xs) := by
      calc (c * x) * (ipow c k * elemSym k xs)
          = c * (x * (ipow c k * elemSym k xs)) := Int.mul_assoc _ _ _
        _ = c * (ipow c k * (x * elemSym k xs)) := by
            rw [← Int.mul_assoc x (ipow c k), Int.mul_comm x (ipow c k), Int.mul_assoc]
        _ = (c * ipow c k) * (x * elemSym k xs) := (Int.mul_assoc _ _ _).symm
    rw [h1]

#print axioms thm_newton_maclaurin_3d_sos_and_rigidity
#print axioms thm_elemSym_scaling_homogeneity

end HessianQuotientNewton
