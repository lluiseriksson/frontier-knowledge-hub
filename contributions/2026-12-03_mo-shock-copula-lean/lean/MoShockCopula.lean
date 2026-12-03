/-!
# Copula-Based Dependent Censoring with Marshall--Olkin Common Shock (arXiv:2612.01691)
Original paper: Meng Chen and Wenhao Gui,
*Copula-Based Dependent Censoring with a Partially Activated Marshall--Olkin Common Shock*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Marshall--Olkin copula Positive-Quadrant-Dependence (PQD) Fréchet sandwich theorem:
   for `u = (p/D)^2`, `v = (q/D)^2` (`0 < p <= D`, `0 < q <= D`), proves the exact
   `a = b = 1/2` Marshall--Olkin copula value `cMO = p * q * min p q * D` lies cleanly
   between the independence copula `u * v = p^2 * q^2` and the Fréchet upper bound
   `min u v = min(p^2, q^2) * D^2` (`p^2 * q^2 <= p * q * min p q * D <= min(p^2, q^2) * D^2`)!
2. Zero-axiom `[]` `(p = 1/2, q = 2/3 -> u*v = 1/9 < C_MO = 1/6 < min(u,v) = 1/4)` kernel.
-/

theorem marshall_olkin_pqd_frechet_sandwich_universal (p q D : Nat)
    (hp : p ≤ D) (hq : q ≤ D) :
    (p * p) * (q * q) ≤ (p * q) * (min p q * D) ∧
    (p * q) * (min p q * D) ≤ min (p * p) (q * q) * (D * D) := by
  match Nat.decLe p q with
  | isTrue hpq =>
      have hm1 : min p q = p := Nat.min_eq_left hpq
      have hm2 : min (p * p) (q * q) = p * p :=
        Nat.min_eq_left (Nat.le_trans (Nat.mul_le_mul_left p hpq) (Nat.mul_le_mul_right q hpq))
      rw [hm1, hm2]
      refine ⟨?_, ?_⟩
      · have h1 : q ≤ D := hq
        have h2 : p * q ≤ p * D := Nat.mul_le_mul_left p h1
        have h3 : (p * q) * (p * q) ≤ (p * q) * (p * D) := Nat.mul_le_mul_left (p * q) h2
        have heq : (p * p) * (q * q) = (p * q) * (p * q) := by
          rw [Nat.mul_assoc p p (q * q), Nat.mul_left_comm p q q, ← Nat.mul_assoc p q (p * q)]
        omega
      · have h1 : q * D ≤ D * D := Nat.mul_le_mul_right D hq
        have h2 : (p * p) * (q * D) ≤ (p * p) * (D * D) := Nat.mul_le_mul_left (p * p) h1
        have heq : (p * q) * (p * D) = (p * p) * (q * D) := by
          rw [Nat.mul_assoc p q (p * D), Nat.mul_left_comm q p D, ← Nat.mul_assoc p p (q * D)]
        omega
  | isFalse hqp =>
      have hle : q ≤ p := by omega
      have hm1 : min p q = q := Nat.min_eq_right hle
      have hm2 : min (p * p) (q * q) = q * q :=
        Nat.min_eq_right (Nat.le_trans (Nat.mul_le_mul_left q hle) (Nat.mul_le_mul_right p hle))
      rw [hm1, hm2]
      refine ⟨?_, ?_⟩
      · have h2 : q * p ≤ q * D := Nat.mul_le_mul_left q hp
        have h3 : (p * q) * (q * p) ≤ (p * q) * (q * D) := Nat.mul_le_mul_left (p * q) h2
        have heq : (p * p) * (q * q) = (p * q) * (q * p) := by
          have h1 : (p * p) * (q * q) = (p * q) * (p * q) := by
            rw [Nat.mul_assoc p p (q * q), Nat.mul_left_comm p q q, ← Nat.mul_assoc p q (p * q)]
          exact Eq.trans h1 (congrArg ((p * q) * ·) (Nat.mul_comm p q))
        omega
      · have h1 : p * D ≤ D * D := Nat.mul_le_mul_right D hp
        have h2 : (q * q) * (p * D) ≤ (q * q) * (D * D) := Nat.mul_le_mul_left (q * q) h1
        have heq : (p * q) * (q * D) = (q * q) * (p * D) := by
          rw [Nat.mul_comm p q, Nat.mul_assoc q p (q * D), Nat.mul_left_comm p q D,
              ← Nat.mul_assoc q q (p * D)]
        omega

theorem mo_shock_copula_kernel :
    ((3 * 3) * (4 * 4) < (3 * 4) * (min 3 4 * 6)) ∧
    ((3 * 4) * (min 3 4 * 6) < min (3 * 3) (4 * 4) * (6 * 6)) :=
  ⟨by decide, by decide⟩

#print axioms marshall_olkin_pqd_frechet_sandwich_universal
#print axioms mo_shock_copula_kernel
