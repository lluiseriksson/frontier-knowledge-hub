/-
  Quadratic Twists of Elliptic Curves E_D : y^2 = x^3 + D^2 A x + D^3 B:
  Exact Discriminant Scaling, j-Invariant Invariance, Twist Composition,
  Rational 2-Torsion Persistence & Square-Twist Integral Isomorphism

  Original paper: Seokhyun Choi (arXiv:2612.01601)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace EllipticQuadraticTwists

def disc (A B : Int) : Int := -16 * (4 * (A * A * A) + 27 * (B * B))
def c4 (A : Int) : Int := -48 * A

private theorem cube_mul (u v : Int) : (u * v) * (u * v) * (u * v) = (u * u * u) * (v * v * v) := by
  calc (u * v) * (u * v) * (u * v)
      = ((u * u) * (v * v)) * (u * v) := by
        have h2 : (u * v) * (u * v) = (u * u) * (v * v) := by
          rw [Int.mul_assoc, ← Int.mul_assoc v u v, Int.mul_comm v u,
              Int.mul_assoc u v v, ← Int.mul_assoc]
        rw [h2]
    _ = (u * u * u) * (v * v * v) := by
        calc ((u * u) * (v * v)) * (u * v)
            = (u * u) * ((v * v) * (u * v)) := Int.mul_assoc _ _ _
          _ = (u * u) * (u * ((v * v) * v)) := by
              rw [← Int.mul_assoc (v * v) u v, Int.mul_comm (v * v) u, Int.mul_assoc u (v * v) v]
          _ = (u * u * u) * (v * v * v) := (Int.mul_assoc _ _ _).symm

private theorem sq_mul (u v : Int) : (u * v) * (u * v) = (u * u) * (v * v) := by
  rw [Int.mul_assoc, ← Int.mul_assoc v u v, Int.mul_comm v u,
      Int.mul_assoc u v v, ← Int.mul_assoc]

private theorem d6_eq_d2_cube (D : Int) :
    (D * D) * (D * D) * (D * D) = (D * D * D) * (D * D * D) := by
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_assoc, Int.mul_assoc, Int.mul_assoc, Int.mul_assoc]

/-- **Theorem 1 (Exact Discriminant Scaling & `j`-Invariant Invariance):**
    For EVERY short Weierstrass curve `E : y^2 = x^3 + A x + B` and EVERY twist `D : Int`:
    (a) `disc (D^2 A) (D^3 B) = D^6 * disc A B`, and
    (b) `c4(D^2 A)^3 * disc A B = c4(A)^3 * disc (D^2 A) (D^3 B)` (exact `j`-invariance). -/
theorem twist_discriminant_and_j_invariance (A B D : Int) :
    let Ad := (D * D) * A
    let Bd := (D * D * D) * B
    let D6 := (D * D) * (D * D) * (D * D)
    disc Ad Bd = D6 * disc A B ∧
    (c4 Ad * c4 Ad * c4 Ad) * disc A B = (c4 A * c4 A * c4 A) * disc Ad Bd := by
  dsimp only
  have hdisc : disc ((D * D) * A) ((D * D * D) * B) =
      ((D * D) * (D * D) * (D * D)) * disc A B := by
    unfold disc
    rw [cube_mul (D * D) A, sq_mul (D * D * D) B, ← d6_eq_d2_cube D]
    let D6 := (D * D) * (D * D) * (D * D)
    change -16 * (4 * (D6 * (A * A * A)) + 27 * (D6 * (B * B))) =
           D6 * (-16 * (4 * (A * A * A) + 27 * (B * B)))
    rw [← Int.mul_assoc 4 D6 (A * A * A), Int.mul_comm 4 D6, Int.mul_assoc D6 4 (A * A * A),
        ← Int.mul_assoc 27 D6 (B * B), Int.mul_comm 27 D6, Int.mul_assoc D6 27 (B * B),
        ← Int.mul_add D6, ← Int.mul_assoc (-16) D6, Int.mul_comm (-16) D6, Int.mul_assoc D6 (-16)]
  constructor
  · exact hdisc
  · rw [hdisc]
    unfold c4
    have hc4 : -48 * ((D * D) * A) = (D * D) * (-48 * A) := by
      rw [← Int.mul_assoc, Int.mul_comm (-48) (D * D), Int.mul_assoc]
    rw [hc4, cube_mul (D * D) (-48 * A)]
    let D6 := (D * D) * (D * D) * (D * D)
    let C := (-48 * A) * (-48 * A) * (-48 * A)
    change (D6 * C) * disc A B = C * (D6 * disc A B)
    rw [Int.mul_comm D6 C, Int.mul_assoc]

/-- **Theorem 2 (Exact Quadratic-Twist Composition Law `E_{D1}_{D2} = E_{D1*D2}`):** -/
theorem twist_composition_law (A B D1 D2 : Int) :
    (D2 * D2) * ((D1 * D1) * A) = ((D1 * D2) * (D1 * D2)) * A ∧
    (D2 * D2 * D2) * ((D1 * D1 * D1) * B) = ((D1 * D2) * (D1 * D2) * (D1 * D2)) * B := by
  constructor
  · rw [← Int.mul_assoc, sq_mul D1 D2, Int.mul_comm (D2 * D2) (D1 * D1)]
  · rw [← Int.mul_assoc, cube_mul D1 D2, Int.mul_comm (D2 * D2 * D2) (D1 * D1 * D1)]

/-- **Theorem 3 (Universal 2-Torsion Persistence & Exact Square-Twist Integral Isomorphism):**
    (a) If `(x, 0)` is a 2-torsion point on `E` (`x^3 + A x + B = 0`), then `(D x, 0)` is a
        2-torsion point on `E_D` for EVERY twist `D` (explaining why 2-torsion must be excluded
        in Choi's moment asymptotics).
    (b) For every square twist `D = k^2`, `(x, y) ∈ E → (k^2 x, k^3 y) ∈ E_{k^2}`. -/
theorem two_torsion_persistence_and_square_twist_iso (A B x y D k : Int) :
    (x * x * x + A * x + B = 0 →
      (D * x) * (D * x) * (D * x) + ((D * D) * A) * (D * x) + (D * D * D) * B = 0) ∧
    (y * y = x * x * x + A * x + B →
      ((k * k * k) * y) * ((k * k * k) * y) =
      ((k * k) * x) * ((k * k) * x) * ((k * k) * x) +
      (((k * k) * (k * k)) * A) * ((k * k) * x) +
      ((k * k) * (k * k) * (k * k)) * B) := by
  constructor
  · intro h0
    have hfac :
        (D * x) * (D * x) * (D * x) + ((D * D) * A) * (D * x) + (D * D * D) * B =
        (D * D * D) * (x * x * x + A * x + B) := by
      rw [cube_mul D x, Int.mul_add, Int.mul_add]
      have hmid : ((D * D) * A) * (D * x) = (D * D * D) * (A * x) := by
        calc ((D * D) * A) * (D * x)
            = (D * D) * (A * (D * x)) := Int.mul_assoc _ _ _
          _ = (D * D) * (D * (A * x)) := by
              rw [← Int.mul_assoc A D x, Int.mul_comm A D, Int.mul_assoc D A x]
          _ = (D * D * D) * (A * x) := (Int.mul_assoc _ _ _).symm
      rw [hmid]
    rw [hfac, h0, Int.mul_zero]
  · intro hpt
    rw [sq_mul (k * k * k) y, hpt, ← d6_eq_d2_cube k, cube_mul (k * k) x, Int.mul_add, Int.mul_add]
    have hmid : (((k * k) * (k * k)) * A) * ((k * k) * x) =
        ((k * k) * (k * k) * (k * k)) * (A * x) := by
      calc (((k * k) * (k * k)) * A) * ((k * k) * x)
          = ((k * k) * (k * k)) * (A * ((k * k) * x)) := Int.mul_assoc _ _ _
        _ = ((k * k) * (k * k)) * ((k * k) * (A * x)) := by
            rw [← Int.mul_assoc A (k * k) x, Int.mul_comm A (k * k), Int.mul_assoc (k * k) A x]
        _ = ((k * k) * (k * k) * (k * k)) * (A * x) := (Int.mul_assoc _ _ _).symm
    rw [hmid]

#print axioms twist_discriminant_and_j_invariance
#print axioms twist_composition_law
#print axioms two_torsion_persistence_and_square_twist_iso

end EllipticQuadraticTwists
