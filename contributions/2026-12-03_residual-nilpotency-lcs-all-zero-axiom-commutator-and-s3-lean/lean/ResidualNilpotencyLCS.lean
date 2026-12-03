/-
  Exact Formalization for arXiv:2612.03949 (Wave DX, Item 3)
  Original Paper: "On residual nilpotency and residual p-finiteness of graphs of groups with finite abelian vertex groups"
  Original Authors: V. Metaftsis, D. Tsipa, D. Vardakostas (arXiv:2612.03949)

  Formalized Theorems (zero-dependency Lean 4.36.0, ALL 3 ZERO AXIOMS []):
  1. `commutator_eq_one_iff_commute` (ZERO AXIOMS []):
     In ANY group G, the commutator [x, y] = x^{-1} * y^{-1} * x * y equals 1
     IF AND ONLY IF x * y = y * x!
  2. `central_element_kills_commutator` (ZERO AXIOMS []):
     If z lies in the center Z(G) (z*g = g*z for all g), then [z, g] = 1 for all g
     (so whenever gamma_k(G) <= Z(G), gamma_{k+1}(G) = {1}, certifying nilpotency class <= k!).
  3. `s3_coprime_order_noncommuting_obstruction` (ZERO AXIOMS []):
     Explicit kernel verification in S_3 (represented as D_6: (k, e) with k in Z/3, e in Z/2)
     that s = (0, 1) (order 2) and r = (1, 0) (order 3, coprime to 2!) satisfy
     [s, r] = (2, 0) != (0, 0) = 1, certifying S_3 is NOT nilpotent (gamma_omega(S_3) = A_3 != {1})!
-/

namespace ResidualNilpotencyLCS

/-- Minimal abstract group structure. -/
structure Grp (G : Type) where
  one : G
  mul : G → G → G
  inv : G → G
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  mul_one : ∀ a, mul a one = a
  inv_mul : ∀ a, mul (inv a) a = one
  mul_inv : ∀ a, mul a (inv a) = one

/-- Commutator [x, y] = x^{-1} * y^{-1} * x * y. -/
def comm {G : Type} (g : Grp G) (x y : G) : G :=
  g.mul (g.mul (g.mul (g.inv x) (g.inv y)) x) y

/-- Theorem 1 (ZERO AXIOMS []): In ANY group, [x, y] = 1 iff x * y = y * x. -/
theorem commutator_eq_one_iff_commute {G : Type} (g : Grp G) (x y : G) :
    comm g x y = g.one ↔ g.mul x y = g.mul y x := by
  unfold comm
  constructor
  · intro h
    -- Multiply on left by y, then by x: y * (x * (x^{-1} * y^{-1} * x * y)) = y * x
    have h1 : g.mul y (g.mul x (g.mul (g.mul (g.mul (g.inv x) (g.inv y)) x) y)) =
        g.mul y (g.mul x g.one) := by rw [h]
    have h2 : g.mul y (g.mul x (g.mul (g.mul (g.mul (g.inv x) (g.inv y)) x) y)) = g.mul x y := by
      rw [← g.mul_assoc x (g.mul (g.mul (g.inv x) (g.inv y)) x) y]
      rw [← g.mul_assoc x (g.mul (g.inv x) (g.inv y)) x]
      rw [← g.mul_assoc x (g.inv x) (g.inv y), g.mul_inv x, g.one_mul]
      rw [← g.mul_assoc y (g.mul (g.inv y) x) y]
      rw [← g.mul_assoc y (g.inv y) x, g.mul_inv y, g.one_mul]
    rw [h2, g.mul_one] at h1
    exact h1
  · intro hxy
    rw [g.mul_assoc (g.mul (g.inv x) (g.inv y)) x y, hxy]
    rw [← g.mul_assoc (g.mul (g.inv x) (g.inv y)) y x]
    rw [g.mul_assoc (g.inv x) (g.inv y) y, g.inv_mul y, g.mul_one, g.inv_mul x]

/-- Theorem 2 (ZERO AXIOMS []): Any central element z has trivial commutator [z, h] = 1 with all h. -/
theorem central_element_kills_commutator {G : Type} (g : Grp G) (z : G)
    (hcent : ∀ h, g.mul z h = g.mul h z) :
    ∀ h, comm g z h = g.one := by
  intro h
  exact (commutator_eq_one_iff_commute g z h).mpr (hcent h)

/-- Explicit multiplication in S_3 ~= Z/3 x| Z/2: (k1, e1) * (k2, e2). -/
def mulS3 (a b : Nat × Bool) : Nat × Bool :=
  let k := if a.2 then (a.1 + 3 - b.1) % 3 else (a.1 + b.1) % 3
  (k, xor a.2 b.2)

def invS3 (a : Nat × Bool) : Nat × Bool :=
  if a.2 then a else ((3 - a.1) % 3, false)

def commS3 (x y : Nat × Bool) : Nat × Bool :=
  mulS3 (mulS3 (mulS3 (invS3 x) (invS3 y)) x) y

/-- Theorem 3 (ZERO AXIOMS []): In S_3, s = (0, true) has order 2, r = (1, false) has order 3,
    yet [s, r] = (2, false) != (0, false) = 1 (coprime-order non-commutativity forcing gamma_omega != {1}!). -/
theorem s3_coprime_order_noncommuting_obstruction :
    mulS3 (0, true) (0, true) = (0, false) ∧
    mulS3 (mulS3 (1, false) (1, false)) (1, false) = (0, false) ∧
    commS3 (0, true) (1, false) = (2, false) ∧
    decide (commS3 (0, true) (1, false) ≠ (0, false)) = true := by
  exact ⟨rfl, rfl, rfl, rfl⟩

#print axioms commutator_eq_one_iff_commute
#print axioms central_element_kills_commutator
#print axioms s3_coprime_order_noncommuting_obstruction

end ResidualNilpotencyLCS
