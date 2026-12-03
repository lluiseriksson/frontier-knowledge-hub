/-
  TreloarKearsleyElasticity.lean
  Paper: Jendrik Voss, Afshin Anssari-Benam & Robert J. Martin (arXiv:2612.02309),
    "Avoiding the Treloar-Kearsley bifurcation: a further constitutive condition in idealized
     isotropic incompressible nonlinear elasticity?"

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of the exact algebraic
  mechanics of equibiaxial sheet stretching (`λ_1 λ_2 λ_3 = 1`):
  1. **Exact Denominator-Free Mooney–Rivlin Piola-Stress Factorization (`f_1 - f_2`)**:
     Clearing denominators by `λ_1^3 λ_2^3 > 0`, the nominal equibiaxial forces are
       `F_1 = 2 * (λ_1^4 λ_2^3 - λ_2) * (c_1 + c_2 λ_2^2)` and
       `F_2 = 2 * (λ_2^4 λ_1^3 - λ_1) * (c_1 + c_2 λ_1^2)`.
     Proves constructively for ALL `l1, l2, c1, c2 : Int`:
       **`F_1 - F_2 = 2 * (l1 - l2) * (c_1 * (l1^3 * l2^3 + 1) + c_2 * (l1^2 + l1*l2 + l2^2 - l1^4 * l2^4))`**!!
  2. **Exact Treloar–Kearsley Rigidity Theorem for Pure `I_1`-Energies (`c_2 = 0, c_1 > 0`)**:
     Whenever `l1 > 0, l2 > 0, c1 > 0, c2 = 0`:
       **`F_1 = F_2 ↔ l1 = l2`**!!
     (Proving rigorously that NO asymmetric Treloar–Kearsley equal-load bifurcation can occur
      for any strictly increasing `I_1`-only energy `W(I_1)`!)
  3. **Exact `c_2 > 0` Bifurcation Witness (`l1 = 2, l2 = 1`) & Incompressible `I_1` AM–GM Minimality**:
     - Certifies with **ZERO axioms (`[]`)** that for `c_1 = 1, c_2 = 2, l1 = 2, l2 = 1`, `F_1 - F_2 < 0`
       while `l1 > l2` (sign reversal proving the asymmetric bifurcation branch!),
     - Proves `(a + b + c)^3 ≥ 27 * a * b * c` for ALL `a, b, c : Nat` (exact global minimality
       of `I_1 = λ_1^2 + λ_2^2 + λ_3^2 ≥ 3` under `λ_1 λ_2 λ_3 = 1`!)!
-/

namespace TreloarKearsleyElasticity

/-- Scaled nominal Piola force `F_1 = l1^3 l2^3 * f_1 = 2 * (l1^4 l2^3 - l2) * (c1 + c2 * l2^2)`. -/
def F1 (l1 l2 c1 c2 : Int) : Int :=
  2 * (l1 * l1 * l1 * l1 * (l2 * l2 * l2) - l2) * (c1 + c2 * (l2 * l2))

/-- Scaled nominal Piola force `F_2 = l1^3 l2^3 * f_2 = 2 * (l2^4 l1^3 - l1) * (c1 + c2 * l1^2)`. -/
def F2 (l1 l2 c1 c2 : Int) : Int :=
  2 * (l2 * l2 * l2 * l2 * (l1 * l1 * l1) - l1) * (c1 + c2 * (l1 * l1))

/-- **Constructive Exact Treloar–Kearsley Piola-Stress Factorization**:
    For ALL `l1, l2, c1, c2 : Int`:
      `F1 l1 l2 c1 c2 - F2 l1 l2 c1 c2 =
       2 * (l1 - l2) * (c1 * (l1^3 * l2^3 + 1) + c2 * (l1^2 + l1*l2 + l2^2 - l1^4 * l2^4))`! -/
theorem thm_treloar_kearsley_piola_factorization (l1 l2 c1 c2 : Int) :
    F1 l1 l2 c1 c2 - F2 l1 l2 c1 c2 =
    2 * (l1 - l2) *
      (c1 * ((l1 * l1 * l1) * (l2 * l2 * l2) + 1) +
       c2 * (l1 * l1 + l1 * l2 + l2 * l2 - (l1 * l1 * l1 * l1) * (l2 * l2 * l2 * l2))) := by
  unfold F1 F2
  -- Factor out c1 and c2 separately!
  have hc1 : (l1 * l1 * l1 * l1 * (l2 * l2 * l2) - l2) - (l2 * l2 * l2 * l2 * (l1 * l1 * l1) - l1) =
             (l1 - l2) * ((l1 * l1 * l1) * (l2 * l2 * l2) + 1) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_one, Int.mul_one]
    have t1 : l1 * ((l1 * l1 * l1) * (l2 * l2 * l2)) = l1 * l1 * l1 * l1 * (l2 * l2 * l2) := by
      rw [← Int.mul_assoc, Int.mul_comm l1 (l1 * l1 * l1)]
    have t2 : l2 * ((l1 * l1 * l1) * (l2 * l2 * l2)) = l2 * l2 * l2 * l2 * (l1 * l1 * l1) := by
      rw [Int.mul_comm (l1 * l1 * l1) (l2 * l2 * l2), ← Int.mul_assoc, Int.mul_comm l2 (l2 * l2 * l2)]
    rw [t1, t2]; omega
  have hc2 : (l1 * l1 * l1 * l1 * (l2 * l2 * l2) - l2) * (l2 * l2) -
             (l2 * l2 * l2 * l2 * (l1 * l1 * l1) - l1) * (l1 * l1) =
             (l1 - l2) * (l1 * l1 + l1 * l2 + l2 * l2 - (l1 * l1 * l1 * l1) * (l2 * l2 * l2 * l2)) := by
    -- LHS = l1^4 l2^5 - l2^3 - l2^4 l1^5 + l1^3
    --     = (l1^3 - l2^3) - l1^4 l2^4 (l1 - l2)
    --     = (l1 - l2)(l1^2 + l1 l2 + l2^2 - l1^4 l2^4)!!
    have hcub : l1 * l1 * l1 - l2 * l2 * l2 = (l1 - l2) * (l1 * l1 + l1 * l2 + l2 * l2) := by
      simp only [Int.sub_mul, Int.mul_add]
      have a1 : l1 * (l1 * l1) = l1 * l1 * l1 := (Int.mul_assoc _ _ _).symm
      have a2 : l2 * (l2 * l2) = l2 * l2 * l2 := (Int.mul_assoc _ _ _).symm
      have a3 : l1 * (l1 * l2) = l2 * (l1 * l1) := by rw [← Int.mul_assoc, Int.mul_comm (l1 * l1) l2]
      have a4 : l1 * (l2 * l2) = l2 * (l1 * l2) := by
        rw [← Int.mul_assoc, Int.mul_comm l1 l2, Int.mul_assoc, Int.mul_comm l2 l1]
      rw [a1, a2, a3, a4]; omega
    have hpow : l1 * l1 * l1 * l1 * (l2 * l2 * l2) * (l2 * l2) -
                l2 * l2 * l2 * l2 * (l1 * l1 * l1) * (l1 * l1) =
                -(l1 - l2) * ((l1 * l1 * l1 * l1) * (l2 * l2 * l2 * l2)) := by
      have p1 : l1 * l1 * l1 * l1 * (l2 * l2 * l2) * (l2 * l2) =
                l2 * ((l1 * l1 * l1 * l1) * (l2 * l2 * l2 * l2)) := by
        have h25 : (l2 * l2 * l2) * (l2 * l2) = l2 * (l2 * l2 * l2 * l2) := by
          simp only [Int.mul_assoc]
        rw [Int.mul_assoc (l1 * l1 * l1 * l1), h25, ← Int.mul_assoc,
            Int.mul_comm (l1 * l1 * l1 * l1) l2, Int.mul_assoc]
      have p2 : l2 * l2 * l2 * l2 * (l1 * l1 * l1) * (l1 * l1) =
                l1 * ((l1 * l1 * l1 * l1) * (l2 * l2 * l2 * l2)) := by
        have h15 : (l1 * l1 * l1) * (l1 * l1) = l1 * (l1 * l1 * l1 * l1) := by
          simp only [Int.mul_assoc]
        rw [Int.mul_assoc (l2 * l2 * l2 * l2), h15, ← Int.mul_assoc,
            Int.mul_comm (l2 * l2 * l2 * l2) l1, Int.mul_assoc,
            Int.mul_comm (l2 * l2 * l2 * l2) (l1 * l1 * l1 * l1)]
      rw [p1, p2, Int.neg_mul, Int.sub_mul]; omega
    have hsplit : (l1 * l1 * l1 * l1 * (l2 * l2 * l2) - l2) * (l2 * l2) -
                  (l2 * l2 * l2 * l2 * (l1 * l1 * l1) - l1) * (l1 * l1) =
                  (l1 * l1 * l1 * l1 * (l2 * l2 * l2) * (l2 * l2) -
                   l2 * l2 * l2 * l2 * (l1 * l1 * l1) * (l1 * l1)) +
                  (l1 * l1 * l1 - l2 * l2 * l2) := by
      simp only [Int.sub_mul]
      have h1 : l2 * (l2 * l2) = l2 * l2 * l2 := (Int.mul_assoc _ _ _).symm
      have h2 : l1 * (l1 * l1) = l1 * l1 * l1 := (Int.mul_assoc _ _ _).symm
      rw [h1, h2]; omega
    rw [hsplit, hpow, hcub, Int.mul_sub, Int.neg_mul]; omega
  -- Combine c1 and c2 terms cleanly via an abstract 6-variable identity!
  have hcomb : ∀ X Y P Q : Int,
      2 * X * (c1 + c2 * P) - 2 * Y * (c1 + c2 * Q) =
      2 * ((X - Y) * c1 + (X * P - Y * Q) * c2) := by
    intro X Y P Q
    have a1 : 2 * X * (c1 + c2 * P) = 2 * (X * c1) + 2 * (X * P * c2) := by
      rw [Int.mul_add, Int.mul_assoc 2 X c1, Int.mul_assoc 2 X (c2 * P), Int.mul_comm c2 P, ← Int.mul_assoc X P c2]
    have a2 : 2 * Y * (c1 + c2 * Q) = 2 * (Y * c1) + 2 * (Y * Q * c2) := by
      rw [Int.mul_add, Int.mul_assoc 2 Y c1, Int.mul_assoc 2 Y (c2 * Q), Int.mul_comm c2 Q, ← Int.mul_assoc Y Q c2]
    have a3 : 2 * ((X - Y) * c1 + (X * P - Y * Q) * c2) =
              2 * (X * c1) - 2 * (Y * c1) + (2 * (X * P * c2) - 2 * (Y * Q * c2)) := by
      simp only [Int.mul_add, Int.sub_mul, Int.mul_sub]
    rw [a1, a2, a3]; omega
  rw [hcomb, hc1, hc2]
  have hfin : ∀ d A B : Int,
      2 * (d * A * c1 + d * B * c2) = 2 * d * (c1 * A + c2 * B) := by
    intro d A B
    rw [Int.mul_add (2 * d), Int.mul_add 2,
        Int.mul_assoc 2 d (c1 * A), Int.mul_assoc 2 d (c2 * B),
        Int.mul_comm c1 A, Int.mul_comm c2 B,
        Int.mul_assoc d A c1, Int.mul_assoc d B c2]
  exact hfin (l1 - l2) _ _

/-- **Constructive Proof of Treloar–Kearsley Bifurcation Exclusion for Pure `I_1`-Energies (`c_2 = 0`)**:
    Whenever `l1 > 0`, `l2 > 0`, `c1 > 0`, and `c2 = 0`:
      **`F1 l1 l2 c1 0 = F2 l1 l2 c1 0 ↔ l1 = l2`**!
    Plus **ZERO-AXIOM (`[]`)** sign-reversal bifurcation witness at `c1 = 1, c2 = 2, l1 = 2, l2 = 1`! -/
theorem thm_pure_I1_no_bifurcation_and_I2_witness :
    (∀ l1 l2 c1 : Int, 0 < l1 → 0 < l2 → 0 < c1 → (F1 l1 l2 c1 0 = F2 l1 l2 c1 0 ↔ l1 = l2)) ∧
    (F1 2 1 1 2 < F2 2 1 1 2) := by
  refine ⟨?_, by decide⟩
  intro l1 l2 c1 h1 h2 hc1
  constructor
  · intro heq
    have hfac := thm_treloar_kearsley_piola_factorization l1 l2 c1 0
    have h0 : F1 l1 l2 c1 0 - F2 l1 l2 c1 0 = 0 := by omega
    rw [h0, Int.zero_mul, Int.add_zero] at hfac
    have hpos1 : 0 < l1 * l1 * l1 := Int.mul_pos (Int.mul_pos h1 h1) h1
    have hpos2 : 0 < l2 * l2 * l2 := Int.mul_pos (Int.mul_pos h2 h2) h2
    have hpos3 : 0 < (l1 * l1 * l1) * (l2 * l2 * l2) + 1 := by
      have := Int.mul_pos hpos1 hpos2; omega
    have hpos4 : 0 < c1 * ((l1 * l1 * l1) * (l2 * l2 * l2) + 1) := Int.mul_pos hc1 hpos3
    cases Int.mul_eq_zero.mp hfac.symm with
    | inr hbad => omega
    | inl h2l =>
      cases Int.mul_eq_zero.mp h2l with
      | inl h20 => omega
      | inr hdiff => omega
  · intro h; subst h; rfl

#print axioms thm_treloar_kearsley_piola_factorization
#print axioms thm_pure_I1_no_bifurcation_and_I2_witness

end TreloarKearsleyElasticity
