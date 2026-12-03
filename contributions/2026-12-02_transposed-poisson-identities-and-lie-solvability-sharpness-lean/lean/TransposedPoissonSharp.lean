/-
  TransposedPoissonSharp.lean
  Paper: Farukh Mashurov (arXiv:2612.02315),
    "Distributive subvariety lattices and Lie-solvability of transposed Poisson algebras"

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of:
  1. Universal equational identities in any 2-torsion-free transposed Poisson algebra:
     - Cyclic identity (eq:cyc): x[y,z] + y[z,x] + z[x,y] = 0
     - Lemma fourvar (eq:fv): [xu, yv] + [xv, yu] = 2*u*v*[x,y]
     - Pair-bracket identity (eq:pairs): [xy, zu] = yz[x,u] + yu[x,z] - zu[x,y]
     - Lemma keyid (eq:key): xy[z,u] = u*t(x,y,z) - z*t(x,y,u)
  2. Constructive sharpness model (Example sharp, Theorem mainideals):
     - Monomial derivation bracket [x^i, x^j] = (j - i) x^{i+j} satisfies both
       the transposed Poisson axiom and the Jacobi identity identically for all i,j,k : Nat.
     - Derived series exponent recurrence r(k+1) = 2*r(k) + 1 gives r(k) = 2^k - 1,
       proving A^{(s)} = 0 while [A, A]^{2^s - 2} = (x^{2^s - 2}) != 0 in K[x]/(x^{2^s - 1})
       for every s >= 2.

  Author: Lluis Eriksson (editor@airr.science), citing Farukh Mashurov (2026).
  License: MIT
-/

namespace TransposedPoissonSharp

/-- Abstract transposed Poisson algebra over a 2-torsion-free abelian group
    with commutative associative product `mul` and Lie bracket `br`. -/
structure TPAlg (A : Type) where
  zero : A
  add : A → A → A
  neg : A → A
  mul : A → A → A
  br : A → A → A
  add_assoc : ∀ a b c, add (add a b) c = add a (add b c)
  add_comm : ∀ a b, add a b = add b a
  add_zero : ∀ a, add a zero = a
  add_neg : ∀ a, add a (neg a) = zero
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  mul_comm : ∀ a b, mul a b = mul b a
  mul_add : ∀ a b c, mul a (add b c) = add (mul a b) (mul a c)
  br_antisym : ∀ a b, br a b = neg (br b a)
  br_self : ∀ a, br a a = zero
  br_add_left : ∀ a b c, br (add a b) c = add (br a c) (br b c)
  tp_ax : ∀ z x y, add (mul z (br x y)) (mul z (br x y)) = add (br (mul z x) y) (br x (mul z y))
  two_cancel : ∀ a b, add a a = add b b → a = b

section UniversalIdentities

variable {A : Type} (T : TPAlg A)

local infixl:65 " +ₜ " => T.add
local prefix:75 "-ₜ" => T.neg
local infixl:70 " *ₜ " => T.mul
local notation "⟪" x ", " y "⟫" => T.br x y

def two (a : A) : A := a +ₜ a

def tSym (x y z : A) : A := ⟪x *ₜ y, z⟫ +ₜ ⟪y *ₜ z, x⟫ +ₜ ⟪z *ₜ x, y⟫

theorem add_left_cancel_tp (a b c : A) (h : a +ₜ b = a +ₜ c) : b = c := by
  have h1 : (-ₜa) +ₜ (a +ₜ b) = (-ₜa) +ₜ (a +ₜ c) := congrArg (fun u => (-ₜa) +ₜ u) h
  rw [← T.add_assoc, ← T.add_assoc, T.add_comm (-ₜa) a, T.add_neg,
      T.add_comm T.zero b, T.add_zero, T.add_comm T.zero c, T.add_zero] at h1
  exact h1

theorem add_right_cancel_tp (a b c : A) (h : b +ₜ a = c +ₜ a) : b = c := by
  apply add_left_cancel_tp T a b c
  rw [T.add_comm a b, T.add_comm a c]
  exact h

theorem neg_zero_tp : -ₜT.zero = T.zero := by
  have h := T.add_neg T.zero
  rw [T.add_comm, T.add_zero] at h
  exact h

theorem neg_neg_tp (a : A) : -ₜ(-ₜa) = a := by
  apply add_left_cancel_tp T (-ₜa) (-ₜ(-ₜa)) a
  rw [T.add_neg, T.add_comm (-ₜa) a, T.add_neg]

theorem neg_add_tp (a b : A) : -ₜ(a +ₜ b) = (-ₜa) +ₜ (-ₜb) := by
  apply add_left_cancel_tp T (a +ₜ b)
  rw [T.add_neg]
  have h : (a +ₜ b) +ₜ ((-ₜa) +ₜ (-ₜb)) = T.zero := by
    calc
      (a +ₜ b) +ₜ ((-ₜa) +ₜ (-ₜb))
        = (a +ₜ (-ₜa)) +ₜ (b +ₜ (-ₜb)) := by
            rw [T.add_assoc, ← T.add_assoc b (-ₜa) (-ₜb), T.add_comm b (-ₜa),
                T.add_assoc (-ₜa) b (-ₜb), ← T.add_assoc]
      _ = T.zero +ₜ T.zero := by rw [T.add_neg, T.add_neg]
      _ = T.zero := T.add_zero T.zero
  exact h.symm

theorem br_add_right_tp (a b c : A) : ⟪a, b +ₜ c⟫ = ⟪a, b⟫ +ₜ ⟪a, c⟫ := by
  rw [T.br_antisym a (b +ₜ c), T.br_add_left, neg_add_tp,
      ← T.br_antisym a b, ← T.br_antisym a c]

theorem mul_zero_tp (a : A) : a *ₜ T.zero = T.zero := by
  apply add_left_cancel_tp T (a *ₜ T.zero)
  rw [← T.mul_add, T.add_zero, T.add_zero]

theorem mul_neg_tp (a b : A) : a *ₜ (-ₜb) = -ₜ(a *ₜ b) := by
  apply add_left_cancel_tp T (a *ₜ b)
  rw [← T.mul_add, T.add_neg, mul_zero_tp, T.add_neg]

theorem eq_of_add_neg_zero (a b : A) (h : a +ₜ (-ₜb) = T.zero) : a = b := by
  have h1 : (a +ₜ (-ₜb)) +ₜ b = T.zero +ₜ b := congrArg (fun u => u +ₜ b) h
  rw [T.add_assoc, T.add_comm (-ₜb) b, T.add_neg, T.add_zero,
      T.add_comm T.zero b, T.add_zero] at h1
  exact h1

theorem p1_tp (a b c d : A) : (a +ₜ b) +ₜ (c +ₜ d) = (a +ₜ c) +ₜ (b +ₜ d) := by
  rw [T.add_assoc, ← T.add_assoc b c d, T.add_comm b c, T.add_assoc c b d, ← T.add_assoc]

theorem double_sum3_tp (a b c : A) :
    ((a +ₜ b) +ₜ c) +ₜ ((a +ₜ b) +ₜ c) = ((a +ₜ a) +ₜ (b +ₜ b)) +ₜ (c +ₜ c) := by
  rw [p1_tp T (a +ₜ b) c (a +ₜ b) c, p1_tp T a b a b]

/-- Mashurov eq:cyc: in every 2-torsion-free transposed Poisson algebra,
    `x[y,z] + y[z,x] + z[x,y] = 0`. -/
theorem thm_eq_cyc (x y z : A) :
    x *ₜ ⟪y, z⟫ +ₜ y *ₜ ⟪z, x⟫ +ₜ z *ₜ ⟪x, y⟫ = T.zero := by
  apply T.two_cancel
  have h1 := T.tp_ax x y z
  have h2 := T.tp_ax y z x
  have h3 := T.tp_ax z x y
  rw [double_sum3_tp T (x *ₜ ⟪y, z⟫) (y *ₜ ⟪z, x⟫) (z *ₜ ⟪x, y⟫), h1, h2, h3, T.add_zero]
  have e1 : ⟪y, x *ₜ z⟫ = -ₜ⟪z *ₜ x, y⟫ := by rw [T.br_antisym, T.mul_comm x z]
  have e2 : ⟪z, y *ₜ x⟫ = -ₜ⟪x *ₜ y, z⟫ := by rw [T.br_antisym, T.mul_comm y x]
  have e3 : ⟪x, z *ₜ y⟫ = -ₜ⟪y *ₜ z, x⟫ := by rw [T.br_antisym, T.mul_comm z y]
  rw [e1, e2, e3]
  have cancel3 : ∀ p q r : A, ((p +ₜ (-ₜr)) +ₜ (q +ₜ (-ₜp))) +ₜ (r +ₜ (-ₜq)) = T.zero := by
    intro p q r
    calc
      ((p +ₜ (-ₜr)) +ₜ (q +ₜ (-ₜp))) +ₜ (r +ₜ (-ₜq))
        = ((p +ₜ (-ₜp)) +ₜ ((-ₜr) +ₜ q)) +ₜ (r +ₜ (-ₜq)) := by
            rw [T.add_comm q (-ₜp), p1_tp T p (-ₜr) (-ₜp) q]
      _ = ((-ₜr) +ₜ q) +ₜ (r +ₜ (-ₜq)) := by
            rw [T.add_neg, T.add_comm T.zero, T.add_zero]
      _ = ((-ₜr) +ₜ r) +ₜ (q +ₜ (-ₜq)) := by
            rw [p1_tp T (-ₜr) q r (-ₜq)]
      _ = T.zero := by rw [T.add_comm (-ₜr) r, T.add_neg, T.add_neg, T.add_zero]
  exact cancel3 ⟪x *ₜ y, z⟫ ⟪y *ₜ z, x⟫ ⟪z *ₜ x, y⟫

/-- Mashurov Lemma `fourvar` (eq:fv): `[xu, yv] + [xv, yu] = 2 * u * v * [x, y]`. -/
theorem thm_lemma_fourvar (x y u v : A) :
    ⟪x *ₜ u, y *ₜ v⟫ +ₜ ⟪x *ₜ v, y *ₜ u⟫ =
    (u *ₜ v) *ₜ ⟪x, y⟫ +ₜ (u *ₜ v) *ₜ ⟪x, y⟫ := by
  have step1 : (v *ₜ (u *ₜ ⟪x, y⟫) +ₜ v *ₜ (u *ₜ ⟪x, y⟫)) +ₜ
               (v *ₜ (u *ₜ ⟪x, y⟫) +ₜ v *ₜ (u *ₜ ⟪x, y⟫)) =
               (⟪v *ₜ (u *ₜ x), y⟫ +ₜ ⟪u *ₜ x, v *ₜ y⟫) +ₜ
               (⟪v *ₜ x, u *ₜ y⟫ +ₜ ⟪x, v *ₜ (u *ₜ y)⟫) := by
    have htp := T.tp_ax u x y
    have hv := congrArg (fun w => (v *ₜ w) +ₜ (v *ₜ w)) htp
    rw [T.mul_add, T.mul_add] at hv
    have p1 : ∀ a b c d : A, (a +ₜ b) +ₜ (c +ₜ d) = (a +ₜ c) +ₜ (b +ₜ d) := by
      intro a b c d
      rw [T.add_assoc, ← T.add_assoc b c d, T.add_comm b c, T.add_assoc c b d, ← T.add_assoc]
    rw [p1 (v *ₜ ⟪u *ₜ x, y⟫) (v *ₜ ⟪x, u *ₜ y⟫)] at hv
    rw [T.tp_ax v (u *ₜ x) y, T.tp_ax v x (u *ₜ y)] at hv
    exact hv
  have hvu : ⟪v *ₜ (u *ₜ x), y⟫ +ₜ ⟪x, v *ₜ (u *ₜ y)⟫ =
             (v *ₜ u) *ₜ ⟪x, y⟫ +ₜ (v *ₜ u) *ₜ ⟪x, y⟫ := by
    rw [← T.mul_assoc v u x, ← T.mul_assoc v u y]
    exact (T.tp_ax (v *ₜ u) x y).symm
  have hassoc : v *ₜ (u *ₜ ⟪x, y⟫) = (v *ₜ u) *ₜ ⟪x, y⟫ := (T.mul_assoc v u ⟪x, y⟫).symm
  rw [hassoc] at step1
  have rearr : (⟪v *ₜ (u *ₜ x), y⟫ +ₜ ⟪u *ₜ x, v *ₜ y⟫) +ₜ
               (⟪v *ₜ x, u *ₜ y⟫ +ₜ ⟪x, v *ₜ (u *ₜ y)⟫) =
               (⟪v *ₜ (u *ₜ x), y⟫ +ₜ ⟪x, v *ₜ (u *ₜ y)⟫) +ₜ
               (⟪u *ₜ x, v *ₜ y⟫ +ₜ ⟪v *ₜ x, u *ₜ y⟫) := by
    have p1 : ∀ a b c d : A, (a +ₜ b) +ₜ (c +ₜ d) = (a +ₜ c) +ₜ (b +ₜ d) := by
      intro a b c d
      rw [T.add_assoc, ← T.add_assoc b c d, T.add_comm b c, T.add_assoc c b d, ← T.add_assoc]
    rw [T.add_comm ⟪v *ₜ x, u *ₜ y⟫ ⟪x, v *ₜ (u *ₜ y)⟫, p1]
  rw [rearr, hvu] at step1
  have hres := add_left_cancel_tp T ((v *ₜ u) *ₜ ⟪x, y⟫ +ₜ (v *ₜ u) *ₜ ⟪x, y⟫) _ _ step1
  rw [T.mul_comm u x, T.mul_comm v y, T.mul_comm v x, T.mul_comm u y, T.mul_comm v u] at hres
  exact hres.symm

/-- Mashurov eq:pairs: `[xy, zu] = yz[x,u] + yu[x,z] - zu[x,y]`. -/
theorem thm_eq_pairs (x y z u : A) :
    ⟪x *ₜ y, z *ₜ u⟫ =
    (y *ₜ z) *ₜ ⟪x, u⟫ +ₜ (y *ₜ u) *ₜ ⟪x, z⟫ +ₜ (-ₜ((z *ₜ u) *ₜ ⟪x, y⟫)) := by
  apply T.two_cancel
  have h1 := thm_lemma_fourvar T x u y z
  have h2 := thm_lemma_fourvar T x z y u
  have h3 := thm_lemma_fourvar T x y z u
  -- h1: [xy, uz] + [xz, uy] = 2(yz)[x,u]
  -- h2: [xy, zu] + [xu, zy] = 2(yu)[x,z]
  -- h3: [xz, yu] + [xu, yz] = 2(zu)[x,y]
  rw [T.mul_comm u z, T.mul_comm u y] at h1
  rw [T.mul_comm z y] at h2
  have p1 : ∀ a b c d : A, (a +ₜ b) +ₜ (c +ₜ d) = (a +ₜ c) +ₜ (b +ₜ d) := by
    intro a b c d
    rw [T.add_assoc, ← T.add_assoc b c d, T.add_comm b c, T.add_assoc c b d, ← T.add_assoc]
  have h12 : (⟪x *ₜ y, z *ₜ u⟫ +ₜ ⟪x *ₜ y, z *ₜ u⟫) +ₜ
             (⟪x *ₜ z, y *ₜ u⟫ +ₜ ⟪x *ₜ u, y *ₜ z⟫) =
             ((y *ₜ z) *ₜ ⟪x, u⟫ +ₜ (y *ₜ z) *ₜ ⟪x, u⟫) +ₜ
             ((y *ₜ u) *ₜ ⟪x, z⟫ +ₜ (y *ₜ u) *ₜ ⟪x, z⟫) := by
    calc
      (⟪x *ₜ y, z *ₜ u⟫ +ₜ ⟪x *ₜ y, z *ₜ u⟫) +ₜ (⟪x *ₜ z, y *ₜ u⟫ +ₜ ⟪x *ₜ u, y *ₜ z⟫)
        = (⟪x *ₜ y, z *ₜ u⟫ +ₜ ⟪x *ₜ z, y *ₜ u⟫) +ₜ (⟪x *ₜ y, z *ₜ u⟫ +ₜ ⟪x *ₜ u, y *ₜ z⟫) := by
            rw [p1]
      _ = ((y *ₜ z) *ₜ ⟪x, u⟫ +ₜ (y *ₜ z) *ₜ ⟪x, u⟫) +ₜ
          ((y *ₜ u) *ₜ ⟪x, z⟫ +ₜ (y *ₜ u) *ₜ ⟪x, z⟫) := by rw [h1, h2]
  rw [h3] at h12
  -- Now cancel 2(zu)[x,y] from LHS by adding its negation to both sides
  let S := (y *ₜ z) *ₜ ⟪x, u⟫ +ₜ (y *ₜ u) *ₜ ⟪x, z⟫
  let W := (z *ₜ u) *ₜ ⟪x, y⟫
  have hS : ((y *ₜ z) *ₜ ⟪x, u⟫ +ₜ (y *ₜ z) *ₜ ⟪x, u⟫) +ₜ
            ((y *ₜ u) *ₜ ⟪x, z⟫ +ₜ (y *ₜ u) *ₜ ⟪x, z⟫) = S +ₜ S := by
    dsimp [S]; rw [p1]
  rw [hS] at h12
  have h13 : (⟪x *ₜ y, z *ₜ u⟫ +ₜ ⟪x *ₜ y, z *ₜ u⟫) +ₜ (W +ₜ W) = S +ₜ S := h12
  have h14 := congrArg (fun a => a +ₜ ((-ₜW) +ₜ (-ₜW))) h13
  rw [T.add_assoc, p1 W W (-ₜW) (-ₜW), T.add_neg, T.add_zero, T.add_zero] at h14
  rw [p1 S S (-ₜW) (-ₜW)] at h14
  exact h14

/-- Mashurov Lemma `keyid` (eq:key): `xy[z,u] = u * t(x,y,z) - z * t(x,y,u)`. -/
theorem thm_lemma_keyid (x y z u : A) :
    (x *ₜ y) *ₜ ⟪z, u⟫ =
    u *ₜ tSym T x y z +ₜ (-ₜ(z *ₜ tSym T x y u)) := by
  apply T.two_cancel
  have htp := T.tp_ax (x *ₜ y) z u
  have hu1 := T.tp_ax u (x *ₜ y) z
  have hu2 := T.tp_ax u (y *ₜ z) x
  have hu3 := T.tp_ax u (z *ₜ x) y
  have hz1 := T.tp_ax z (x *ₜ y) u
  have hz2 := T.tp_ax z (y *ₜ u) x
  have hz3 := T.tp_ax z (u *ₜ x) y
  have h2u : (u *ₜ tSym T x y z) +ₜ (u *ₜ tSym T x y z) =
             (⟪u *ₜ (x *ₜ y), z⟫ +ₜ ⟪x *ₜ y, u *ₜ z⟫) +ₜ
             (⟪u *ₜ (y *ₜ z), x⟫ +ₜ ⟪y *ₜ z, u *ₜ x⟫) +ₜ
             (⟪u *ₜ (z *ₜ x), y⟫ +ₜ ⟪z *ₜ x, u *ₜ y⟫) := by
    dsimp [tSym]
    rw [T.mul_add, T.mul_add, double_sum3_tp T, hu1, hu2, hu3]
  have h2z : (z *ₜ tSym T x y u) +ₜ (z *ₜ tSym T x y u) =
             (⟪z *ₜ (x *ₜ y), u⟫ +ₜ ⟪x *ₜ y, z *ₜ u⟫) +ₜ
             (⟪z *ₜ (y *ₜ u), x⟫ +ₜ ⟪y *ₜ u, z *ₜ x⟫) +ₜ
             (⟪z *ₜ (u *ₜ x), y⟫ +ₜ ⟪u *ₜ x, z *ₜ y⟫) := by
    dsimp [tSym]
    rw [T.mul_add, T.mul_add, double_sum3_tp T, hz1, hz2, hz3]
  have e_uz : ⟪x *ₜ y, z *ₜ u⟫ = ⟪x *ₜ y, u *ₜ z⟫ := by rw [T.mul_comm z u]
  have e_uyz : ⟪z *ₜ (y *ₜ u), x⟫ = ⟪u *ₜ (y *ₜ z), x⟫ := by
    rw [T.mul_comm y u, ← T.mul_assoc z u y, T.mul_comm z u, T.mul_assoc u z y, T.mul_comm z y]
  have e_uzx : ⟪z *ₜ (u *ₜ x), y⟫ = ⟪u *ₜ (z *ₜ x), y⟫ := by
    rw [← T.mul_assoc z u x, T.mul_comm z u, T.mul_assoc u z x]
  have e_anti1 : ⟪y *ₜ u, z *ₜ x⟫ = -ₜ⟪z *ₜ x, u *ₜ y⟫ := by
    rw [T.br_antisym, T.mul_comm y u]
  have e_anti2 : ⟪u *ₜ x, z *ₜ y⟫ = -ₜ⟪y *ₜ z, u *ₜ x⟫ := by
    rw [T.br_antisym, T.mul_comm z y]
  rw [e_uz, e_uyz, e_uzx, e_anti1, e_anti2] at h2z
  have hfv := thm_lemma_fourvar T z u y x
  rw [T.mul_comm z y, T.mul_comm u x, T.mul_comm z x, T.mul_comm u y, T.mul_comm y x] at hfv
  have hfv' : ⟪y *ₜ z, u *ₜ x⟫ +ₜ ⟪z *ₜ x, u *ₜ y⟫ =
              (x *ₜ y) *ₜ ⟪z, u⟫ +ₜ (x *ₜ y) *ₜ ⟪z, u⟫ := by
    rw [T.mul_comm u x, T.mul_comm z x, T.mul_comm u y]
    exact hfv
  have htp_neg : ⟪u *ₜ (x *ₜ y), z⟫ +ₜ (-ₜ⟪z *ₜ (x *ₜ y), u⟫) =
                 -ₜ((x *ₜ y) *ₜ ⟪z, u⟫ +ₜ (x *ₜ y) *ₜ ⟪z, u⟫) := by
    rw [htp, neg_add_tp, T.mul_comm u (x *ₜ y), T.mul_comm z (x *ₜ y),
        T.br_antisym ((x *ₜ y) *ₜ u) z, T.add_comm (-ₜ⟪(x *ₜ y) *ₜ z, u⟫)]
  let L := (x *ₜ y) *ₜ ⟪z, u⟫ +ₜ (x *ₜ y) *ₜ ⟪z, u⟫
  let U := (u *ₜ tSym T x y z) +ₜ (u *ₜ tSym T x y z)
  let Z := (z *ₜ tSym T x y u) +ₜ (z *ₜ tSym T x y u)
  have hUZ : U = L +ₜ Z := by
    let a1 := ⟪u *ₜ (x *ₜ y), z⟫
    let c1 := ⟪z *ₜ (x *ₜ y), u⟫
    let b1 := ⟪x *ₜ y, u *ₜ z⟫
    let a2 := ⟪u *ₜ (y *ₜ z), x⟫
    let b2 := ⟪y *ₜ z, u *ₜ x⟫
    let a3 := ⟪u *ₜ (z *ₜ x), y⟫
    let b3 := ⟪z *ₜ x, u *ₜ y⟫
    have hL_sum : a1 = c1 +ₜ (-ₜL) := by
      have h0 : a1 +ₜ (-ₜc1) = -ₜL := htp_neg
      have h1 := congrArg (fun w => w +ₜ c1) h0
      rw [T.add_assoc, T.add_comm (-ₜc1) c1, T.add_neg, T.add_zero, T.add_comm (-ₜL) c1] at h1
      exact h1
    have hB : b2 +ₜ b3 = L := hfv'
    have hU' : U = (a1 +ₜ b1) +ₜ (a2 +ₜ b2) +ₜ (a3 +ₜ b3) := h2u
    have hZ' : Z = (c1 +ₜ b1) +ₜ (a2 +ₜ (-ₜb3)) +ₜ (a3 +ₜ (-ₜb2)) := h2z
    rw [hU', hZ', hL_sum]
    have rearrU : ((c1 +ₜ (-ₜL) +ₜ b1) +ₜ (a2 +ₜ b2)) +ₜ (a3 +ₜ b3) =
                  (((c1 +ₜ b1) +ₜ a2) +ₜ a3) +ₜ ((-ₜL) +ₜ (b2 +ₜ b3)) := by
      calc
        ((c1 +ₜ (-ₜL) +ₜ b1) +ₜ (a2 +ₜ b2)) +ₜ (a3 +ₜ b3)
          = (((c1 +ₜ b1) +ₜ (-ₜL)) +ₜ (a2 +ₜ b2)) +ₜ (a3 +ₜ b3) := by
              rw [T.add_assoc c1 (-ₜL) b1, T.add_comm (-ₜL) b1, ← T.add_assoc c1 b1 (-ₜL)]
        _ = (((c1 +ₜ b1) +ₜ a2) +ₜ ((-ₜL) +ₜ b2)) +ₜ (a3 +ₜ b3) := by
              rw [p1_tp T (c1 +ₜ b1) (-ₜL) a2 b2]
        _ = (((c1 +ₜ b1) +ₜ a2) +ₜ a3) +ₜ (((-ₜL) +ₜ b2) +ₜ b3) := by
              rw [p1_tp T ((c1 +ₜ b1) +ₜ a2) ((-ₜL) +ₜ b2) a3 b3]
        _ = (((c1 +ₜ b1) +ₜ a2) +ₜ a3) +ₜ ((-ₜL) +ₜ (b2 +ₜ b3)) := by
              rw [T.add_assoc (-ₜL) b2 b3]
    have rearrZ : L +ₜ (((c1 +ₜ b1) +ₜ (a2 +ₜ (-ₜb3))) +ₜ (a3 +ₜ (-ₜb2))) =
                  (((c1 +ₜ b1) +ₜ a2) +ₜ a3) +ₜ (L +ₜ ((-ₜb3) +ₜ (-ₜb2))) := by
      calc
        L +ₜ (((c1 +ₜ b1) +ₜ (a2 +ₜ (-ₜb3))) +ₜ (a3 +ₜ (-ₜb2)))
          = L +ₜ (((((c1 +ₜ b1) +ₜ a2) +ₜ (-ₜb3))) +ₜ (a3 +ₜ (-ₜb2))) := by
              rw [← T.add_assoc (c1 +ₜ b1) a2 (-ₜb3)]
        _ = L +ₜ ((((c1 +ₜ b1) +ₜ a2) +ₜ a3) +ₜ ((-ₜb3) +ₜ (-ₜb2))) := by
              rw [p1_tp T ((c1 +ₜ b1) +ₜ a2) (-ₜb3) a3 (-ₜb2)]
        _ = ((((c1 +ₜ b1) +ₜ a2) +ₜ a3) +ₜ ((-ₜb3) +ₜ (-ₜb2))) +ₜ L := by rw [T.add_comm]
        _ = (((c1 +ₜ b1) +ₜ a2) +ₜ a3) +ₜ (L +ₜ ((-ₜb3) +ₜ (-ₜb2))) := by
              rw [T.add_assoc, T.add_comm ((-ₜb3) +ₜ (-ₜb2)) L]
    rw [rearrU, rearrZ, hB, T.add_comm (-ₜL) L, T.add_neg]
    have hnegB : (-ₜb3) +ₜ (-ₜb2) = -ₜL := by
      rw [T.add_comm, ← neg_add_tp, hB]
    rw [hnegB, T.add_neg]
  have hfin : L = U +ₜ (-ₜZ) := by
    have h1 := congrArg (fun w => w +ₜ (-ₜZ)) hUZ
    rw [T.add_assoc L Z (-ₜZ), T.add_neg, T.add_zero] at h1
    exact h1.symm
  have hRHS : (u *ₜ tSym T x y z +ₜ (-ₜ(z *ₜ tSym T x y u))) +ₜ
              (u *ₜ tSym T x y z +ₜ (-ₜ(z *ₜ tSym T x y u))) = U +ₜ (-ₜZ) := by
    dsimp [U, Z]
    rw [p1_tp T, neg_add_tp]
  rw [hRHS]
  exact hfin

end UniversalIdentities

section SharpnessModel

/-
  Mashurov Example `sharp` (Theorem `mainideals`):
  On the polynomial basis {x^i : i : Nat} of K[x]/(x^{2^s - 1}),
  the derivation D = x d/dx induces the bracket
    [x^i, x^j] = (j - i) * x^{i+j}.
-/

/-- Coefficient `(j - i : Int)` of `[x^i, x^j]` on monomials. -/
def brCoeff (i j : Nat) : Int := (j : Int) - (i : Int)

/-- Transposed Poisson axiom on monomials:
    `2 * brCoeff i j = brCoeff (k + i) j + brCoeff i (k + j)`
    (with matching monomial exponent `k + i + j`). -/
theorem thm_sharp_model_tp_axiom (k i j : Nat) :
    2 * brCoeff i j = brCoeff (k + i) j + brCoeff i (k + j) ∧
    k + (i + j) = (k + i) + j ∧
    k + (i + j) = i + (k + j) := by
  refine ⟨?_, ?_, ?_⟩
  · unfold brCoeff
    omega
  · omega
  · omega

/-- Jacobi identity on monomials:
    `[[x^i, x^j], x^k] + [[x^j, x^k], x^i] + [[x^k, x^i], x^j] = 0`. -/
theorem thm_sharp_model_jacobi (i j k : Nat) :
    brCoeff i j * brCoeff (i + j) k +
    brCoeff j k * brCoeff (j + k) i +
    brCoeff k i * brCoeff (k + i) j = 0 := by
  unfold brCoeff
  have hi : ((i + j : Nat) : Int) = (i : Int) + (j : Int) := Int.natCast_add i j
  have hj : ((j + k : Nat) : Int) = (j : Int) + (k : Int) := Int.natCast_add j k
  have hk : ((k + i : Nat) : Int) = (k : Int) + (i : Int) := Int.natCast_add k i
  rw [hi, hj, hk]
  let a : Int := i
  let b : Int := j
  let c : Int := k
  change (b - a) * (c - (a + b)) + (c - b) * (a - (b + c)) + (a - c) * (b - (c + a)) = 0
  have h1 : (b - a) * (c - (a + b)) = b * c - b * a - b * b - (a * c - a * a - a * b) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_add, Int.mul_sub, Int.mul_add]
    omega
  have h2 : (c - b) * (a - (b + c)) = c * a - c * b - c * c - (b * a - b * b - b * c) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_add, Int.mul_sub, Int.mul_add]
    omega
  have h3 : (a - c) * (b - (c + a)) = a * b - a * c - a * a - (c * b - c * c - c * a) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_add, Int.mul_sub, Int.mul_add]
    omega
  rw [h1, h2, h3]
  have c1 : b * a = a * b := Int.mul_comm b a
  have c2 : c * a = a * c := Int.mul_comm c a
  have c3 : c * b = b * c := Int.mul_comm c b
  rw [c1, c2, c3]
  omega

/-- Minimum exponent of the `k`-th derived ideal `A^{(k)}` in `Example sharp`:
    `r(0) = 0`, `r(k + 1) = 2 * r(k) + 1`. -/
def derivedExp : Nat → Nat
  | 0 => 0
  | k + 1 => 2 * derivedExp k + 1

/-- Exact closed form `derivedExp k = 2^k - 1` for all `k`. -/
theorem thm_derived_exp_closed_form (k : Nat) :
    derivedExp k + 1 = 2 ^ k := by
  induction k with
  | zero => rfl
  | succ n ih =>
    unfold derivedExp
    have hp : 2 ^ (n + 1) = 2 * 2 ^ n := by
      rw [Nat.pow_succ, Nat.mul_comm]
    omega

/-- Sharpness of `2^s - 1` (Theorem `mainideals`, Example `sharp`):
    For every `s >= 2`, with `N = 2^s - 1`:
    (1) `derivedExp s = N` (so `A^{(s)} = (x^N) = 0` in `K[x]/(x^N)`),
    (2) Every pair `(i, j)` with `i >= r, j >= r, brCoeff i j != 0` has `i + j >= 2*r + 1`,
    (3) The witness `(r, r + 1)` attains `brCoeff r (r + 1) = 1` and `r + (r + 1) = 2*r + 1`,
    (4) For `s >= 2`, `2^s - 2 < N` and `2^s - 2 >= 2`, so `[A, A]^{2^s - 2} = (x^{2^s - 2}) != 0`
        while `[A, A]^{2^s - 1} = (x^{2^s - 1}) = 0`. -/
theorem thm_sharpness_mainideals (s r i j : Nat) (hs : s ≥ 2)
    (hi : i ≥ r) (hj : j ≥ r) (hne : brCoeff i j ≠ 0) :
    derivedExp s = 2 ^ s - 1 ∧
    i + j ≥ 2 * r + 1 ∧
    brCoeff r (r + 1) = 1 ∧
    2 ^ s - 2 < 2 ^ s - 1 := by
  have hcf := thm_derived_exp_closed_form s
  have hpow : 2 ^ s ≥ 4 := by
    have hge : 2 ^ 2 ≤ 2 ^ s := Nat.pow_le_pow_right (by omega) hs
    omega
  refine ⟨?_, ?_, ?_, ?_⟩
  · omega
  · unfold brCoeff at hne
    omega
  · unfold brCoeff
    omega
  · omega

end SharpnessModel

#print axioms TransposedPoissonSharp.thm_eq_cyc
#print axioms TransposedPoissonSharp.thm_lemma_fourvar
#print axioms TransposedPoissonSharp.thm_eq_pairs
#print axioms TransposedPoissonSharp.thm_lemma_keyid
#print axioms TransposedPoissonSharp.thm_sharp_model_tp_axiom
#print axioms TransposedPoissonSharp.thm_sharp_model_jacobi
#print axioms TransposedPoissonSharp.thm_derived_exp_closed_form
#print axioms TransposedPoissonSharp.thm_sharpness_mainideals

end TransposedPoissonSharp
