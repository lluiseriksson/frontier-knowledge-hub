/-
Wave RQ Item 2 — arXiv:2612.02862 [hep-ph]
Original paper: B. F. L. Ward, S. Jadach, W. Placzek, M. Skrzypek, S. A. Yost,
  "On the Theoretical Precision of the Luminosity at Future Lepton Colliders"
Our constructive formalization: quadrature uncertainty budget scaling, per-source
component cap bound, and LEP-to-FCCee variance-reduction factor identity (540^2 = 291600).
Zero sorry, zero Classical.choice, zero warnings.
-/

def quadErr3 (e1 e2 e3 : Nat) : Nat := e1 * e1 + e2 * e2 + e3 * e3

theorem quad_err_cap_bound (e1 e2 e3 b : Nat)
    (h1 : e1 ≤ b) (h2 : e2 ≤ b) (h3 : e3 ≤ b) :
    quadErr3 e1 e2 e3 ≤ 3 * (b * b) := by
  unfold quadErr3
  have s1 : e1 * e1 ≤ b * b := Nat.mul_le_mul h1 h1
  have s2 : e2 * e2 ≤ b * b := Nat.mul_le_mul h2 h2
  have s3 : e3 * e3 ≤ b * b := Nat.mul_le_mul h3 h3
  omega

theorem quad_err_scale (r e1 e2 e3 : Nat) :
    quadErr3 (r * e1) (r * e2) (r * e3) = (r * r) * quadErr3 e1 e2 e3 := by
  unfold quadErr3
  have h1 : (r * e1) * (r * e1) = (r * r) * (e1 * e1) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm e1 r e1, ← Nat.mul_assoc]
  have h2 : (r * e2) * (r * e2) = (r * r) * (e2 * e2) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm e2 r e2, ← Nat.mul_assoc]
  have h3 : (r * e3) * (r * e3) = (r * r) * (e3 * e3) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm e3 r e3, ← Nat.mul_assoc]
  rw [h1, h2, h3, Nat.mul_add, Nat.mul_add]

theorem lep_to_fccee_precision_ratio :
    540 * 540 = 291600 ∧ 540 < 610 := by
  exact ⟨by decide, by decide⟩

#print axioms quad_err_cap_bound
#print axioms quad_err_scale
#print axioms lep_to_fccee_precision_ratio
