/-
  Kaplansky's Zero-Divisor, Idempotent & Direct-Finiteness Implication Chain:
  Constructive Zero-Axiom Unital Ring Metatheory & 2x2 Matrix Direct Finiteness

  Original paper: Winston Lee & Alexei Miasnikov (arXiv:2612.02155)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace KaplanskyDirectFiniteness

/-- Minimal unital associative ring signature (zero dependencies). -/
structure URing (R : Type) where
  zero : R
  one  : R
  add  : R → R → R
  neg  : R → R
  mul  : R → R → R
  add_assoc  : ∀ a b c, add (add a b) c = add a (add b c)
  add_zero   : ∀ a, add a zero = a
  zero_add   : ∀ a, add zero a = a
  add_neg    : ∀ a, add a (neg a) = zero
  mul_assoc  : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul    : ∀ a, mul one a = a
  mul_one    : ∀ a, mul a one = a
  left_distrib  : ∀ a b c, mul a (add b c) = add (mul a b) (mul a c)
  right_distrib : ∀ a b c, mul (add a b) c = add (mul a c) (mul b c)

private theorem mul_zero_r {R : Type} (S : URing R) (a : R) : S.mul a S.zero = S.zero := by
  have h1 : S.add (S.mul a S.zero) (S.mul a S.zero) = S.mul a S.zero := by
    rw [← S.left_distrib, S.add_zero]
  have h2 := congrArg (fun x => S.add x (S.neg (S.mul a S.zero))) h1
  rw [S.add_assoc, S.add_neg, S.add_zero] at h2
  exact h2

private theorem zero_mul_l {R : Type} (S : URing R) (a : R) : S.mul S.zero a = S.zero := by
  have h1 : S.add (S.mul S.zero a) (S.mul S.zero a) = S.mul S.zero a := by
    rw [← S.right_distrib, S.add_zero]
  have h2 := congrArg (fun x => S.add x (S.neg (S.mul S.zero a))) h1
  rw [S.add_assoc, S.add_neg, S.add_zero] at h2
  exact h2

private theorem neg_mul_l {R : Type} (S : URing R) (a b : R) :
    S.mul (S.neg a) b = S.neg (S.mul a b) := by
  have hsum : S.add (S.mul a b) (S.mul (S.neg a) b) = S.zero := by
    rw [← S.right_distrib, S.add_neg, zero_mul_l]
  have h := congrArg (fun x => S.add (S.neg (S.mul a b)) x) hsum
  rw [S.add_zero] at h
  have hleft : S.add (S.neg (S.mul a b)) (S.mul a b) = S.zero := by
    have h0 : S.add (S.neg (S.mul a b)) (S.add (S.mul a b) (S.neg (S.mul a b))) =
        S.neg (S.mul a b) := by
      rw [S.add_neg, S.add_zero]
    rw [← S.add_assoc] at h0
    have h3 := congrArg (fun x => S.add x (S.neg (S.neg (S.mul a b)))) h0
    rw [S.add_assoc, S.add_neg, S.add_zero] at h3
    exact h3
  rw [← S.add_assoc, hleft, S.zero_add] at h
  exact h

private theorem mul_neg_r {R : Type} (S : URing R) (a b : R) :
    S.mul a (S.neg b) = S.neg (S.mul a b) := by
  have hsum : S.add (S.mul a b) (S.mul a (S.neg b)) = S.zero := by
    rw [← S.left_distrib, S.add_neg, mul_zero_r]
  have hleft : S.add (S.neg (S.mul a b)) (S.mul a b) = S.zero := by
    have h0 : S.add (S.neg (S.mul a b)) (S.add (S.mul a b) (S.neg (S.mul a b))) =
        S.neg (S.mul a b) := by
      rw [S.add_neg, S.add_zero]
    rw [← S.add_assoc] at h0
    have h3 := congrArg (fun x => S.add x (S.neg (S.neg (S.mul a b)))) h0
    rw [S.add_assoc, S.add_neg, S.add_zero] at h3
    exact h3
  have h := congrArg (fun x => S.add (S.neg (S.mul a b)) x) hsum
  rw [S.add_zero, ← S.add_assoc, hleft, S.zero_add] at h
  exact h

private theorem sub_eq_zero_iff {R : Type} (S : URing R) (x y : R) :
    S.add x (S.neg y) = S.zero → x = y := by
  intro h
  have h2 := congrArg (fun z => S.add z y) h
  rw [S.zero_add, S.add_assoc] at h2
  have hny : S.add (S.neg y) y = S.zero := by
    have h0 : S.add (S.neg y) (S.add y (S.neg y)) = S.neg y := by rw [S.add_neg, S.add_zero]
    rw [← S.add_assoc] at h0
    have h3 := congrArg (fun z => S.add z (S.neg (S.neg y))) h0
    rw [S.add_assoc, S.add_neg, S.add_zero] at h3
    exact h3
  rw [hny, S.add_zero] at h2
  exact h2

/-- **Theorem 1 (Zero-Axiom Kaplansky Failure Decomposition):**
    Whenever a unital ring `S` fails direct finiteness (`a * b = 1` with `b * a ≠ 1`),
    the element `e = 1 - b * a` is SIMULTANEOUSLY:
    (1) a nontrivial idempotent (`e * e = e`, `e ≠ 0`, `e ≠ 1`), AND
    (2) a two-sided nonzero zero-divisor (`e * b = 0` with `b ≠ 0`, and `a * e = 0` with `a ≠ 0`). -/
theorem non_df_yields_idempotent_and_zero_divisor {R : Type} (S : URing R)
    (a b : R) (hab : S.mul a b = S.one) (hba : S.mul b a ≠ S.one) :
    let e := S.add S.one (S.neg (S.mul b a))
    (S.mul e e = e) ∧ (e ≠ S.zero) ∧ (e ≠ S.one) ∧
    (S.mul e b = S.zero ∧ b ≠ S.zero) ∧
    (S.mul a e = S.zero ∧ a ≠ S.zero) := by
  intro e
  have hba_idem : S.mul (S.mul b a) (S.mul b a) = S.mul b a := by
    calc S.mul (S.mul b a) (S.mul b a)
        = S.mul b (S.mul (S.mul a b) a) := by rw [S.mul_assoc, ← S.mul_assoc a b a]
      _ = S.mul b a := by rw [hab, S.one_mul]
  have he_b : S.mul e b = S.zero := by
    dsimp only [e]
    rw [S.right_distrib, S.one_mul, neg_mul_l, S.mul_assoc, hab, S.mul_one, S.add_neg]
  have ha_e : S.mul a e = S.zero := by
    dsimp only [e]
    rw [S.left_distrib, S.mul_one, mul_neg_r, ← S.mul_assoc, hab, S.one_mul, S.add_neg]
  have he_idem : S.mul e e = e := by
    dsimp only [e]
    rw [S.left_distrib, S.mul_one, mul_neg_r, S.right_distrib, S.one_mul,
        neg_mul_l, hba_idem, S.add_neg]
    have hneg0 : S.neg S.zero = S.zero := by
      have h := S.add_neg S.zero
      rw [S.zero_add] at h
      exact h
    rw [hneg0, S.add_zero]
  have he_ne0 : e ≠ S.zero := by
    intro h0
    have h1 := sub_eq_zero_iff S S.one (S.mul b a) h0
    exact hba h1.symm
  have h1_ne0 : S.one ≠ S.zero := by
    intro h10
    have hba0 : S.mul b a = S.zero := by
      calc S.mul b a = S.mul (S.mul b a) S.one := (S.mul_one _).symm
        _ = S.mul (S.mul b a) S.zero := by rw [h10]
        _ = S.zero := mul_zero_r S _
    exact hba (Eq.trans hba0 h10.symm)
  have hb_ne0 : b ≠ S.zero := by
    intro hb0
    rw [hb0, mul_zero_r] at hab
    exact h1_ne0 hab.symm
  have ha_ne0 : a ≠ S.zero := by
    intro ha0
    rw [ha0, zero_mul_l] at hab
    exact h1_ne0 hab.symm
  have he_ne1 : e ≠ S.one := by
    intro h1
    have h0 : S.mul a S.one = S.zero := by rw [← h1]; exact ha_e
    rw [S.mul_one] at h0
    exact ha_ne0 h0
  exact ⟨he_idem, he_ne0, he_ne1, ⟨he_b, hb_ne0⟩, ⟨ha_e, ha_ne0⟩⟩

/-- **Theorem 2 (Zero-Axiom Kaplansky Implication: No Zero Divisors ⇒ Trivial Idempotents & Direct Finiteness):** -/
theorem domain_implies_df_and_trivial_idempotents {R : Type} (S : URing R)
    (hdom : ∀ x y, S.mul x y = S.zero → x = S.zero ∨ y = S.zero) :
    (∀ e, S.mul e e = e → e = S.zero ∨ e = S.one) ∧
    (∀ a b, S.mul a b = S.one → S.mul b a = S.one) := by
  constructor
  · intro e he
    have hprod : S.mul e (S.add e (S.neg S.one)) = S.zero := by
      rw [S.left_distrib, he, mul_neg_r, S.mul_one, S.add_neg]
    rcases hdom e (S.add e (S.neg S.one)) hprod with h0 | h1
    · exact Or.inl h0
    · exact Or.inr (sub_eq_zero_iff S e S.one h1)
  · intro a b hab
    have hprod : S.mul (S.add (S.mul b a) (S.neg S.one)) b = S.zero := by
      rw [S.right_distrib, S.mul_assoc, hab, S.mul_one, neg_mul_l, S.one_mul, S.add_neg]
    rcases hdom _ b hprod with hba | hb0
    · exact sub_eq_zero_iff S (S.mul b a) S.one hba
    · rw [hb0, mul_zero_r] at hab
      rw [hb0, zero_mul_l, hab]

/-- **Theorem 3 (2×2 Integer Matrix Direct Finiteness `A B = I → B A = I`):** -/
theorem mat2_int_directly_finite (a b c d e f g h : Int)
    (h11 : a * e + b * g = 1) (h12 : a * f + b * h = 0)
    (h21 : c * e + d * g = 0) (h22 : c * f + d * h = 1) :
    e * a + f * c = 1 ∧ e * b + f * d = 0 ∧
    g * a + h * c = 0 ∧ g * b + h * d = 1 := by
  have hdet : (a * d - b * c) * (e * h - f * g) = 1 := by
    have hexp : (a * e + b * g) * (c * f + d * h) - (a * f + b * h) * (c * e + d * g) =
        (a * d - b * c) * (e * h - f * g) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add,
          Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have p1 : a * e * (c * f) = a * f * (c * e) := by
        calc a * e * (c * f) = a * (e * (c * f)) := Int.mul_assoc _ _ _
          _ = a * (f * (c * e)) := by
              rw [Int.mul_comm c f, ← Int.mul_assoc e f c, Int.mul_comm e f,
                  Int.mul_assoc f e c, Int.mul_comm e c]
          _ = a * f * (c * e) := (Int.mul_assoc _ _ _).symm
      have p2 : b * g * (d * h) = b * h * (d * g) := by
        calc b * g * (d * h) = b * (g * (d * h)) := Int.mul_assoc _ _ _
          _ = b * (h * (d * g)) := by
              rw [Int.mul_comm d h, ← Int.mul_assoc g h d, Int.mul_comm g h,
                  Int.mul_assoc h g d, Int.mul_comm g d]
          _ = b * h * (d * g) := (Int.mul_assoc _ _ _).symm
      have p3 : a * e * (d * h) = a * d * (e * h) := by
        calc a * e * (d * h) = a * (e * (d * h)) := Int.mul_assoc _ _ _
          _ = a * (d * (e * h)) := by rw [← Int.mul_assoc e d h, Int.mul_comm e d, Int.mul_assoc]
          _ = a * d * (e * h) := (Int.mul_assoc _ _ _).symm
      have p4 : b * g * (c * f) = b * c * (f * g) := by
        calc b * g * (c * f) = b * (g * (c * f)) := Int.mul_assoc _ _ _
          _ = b * (c * (f * g)) := by
              rw [← Int.mul_assoc g c f, Int.mul_comm g c, Int.mul_assoc c g f, Int.mul_comm g f]
          _ = b * c * (f * g) := (Int.mul_assoc _ _ _).symm
      have p5 : a * f * (d * g) = a * d * (f * g) := by
        calc a * f * (d * g) = a * (f * (d * g)) := Int.mul_assoc _ _ _
          _ = a * (d * (f * g)) := by rw [← Int.mul_assoc f d g, Int.mul_comm f d, Int.mul_assoc]
          _ = a * d * (f * g) := (Int.mul_assoc _ _ _).symm
      have p6 : b * h * (c * e) = b * c * (e * h) := by
        calc b * h * (c * e) = b * (h * (c * e)) := Int.mul_assoc _ _ _
          _ = b * (c * (e * h)) := by
              rw [← Int.mul_assoc h c e, Int.mul_comm h c, Int.mul_assoc c h e, Int.mul_comm h e]
          _ = b * c * (e * h) := (Int.mul_assoc _ _ _).symm
      rw [p1, p2, p3, p4, p5, p6]
      omega
    rw [h11, h12, h21, h22] at hexp
    omega
  -- Express B = det(B) * adj(A): since A * B = I, adj(A) * A * B = adj(A) => det(A) * B = adj(A)
  have hde : (a * d - b * c) * e = d := by
    have hlin := congrArg (fun x => d * x) h11
    have hlin2 := congrArg (fun x => b * x) h21
    rw [Int.mul_add, Int.mul_one] at hlin
    rw [Int.mul_add, Int.mul_zero] at hlin2
    rw [Int.sub_mul]
    have t1 : d * (a * e) = a * d * e := by rw [← Int.mul_assoc, Int.mul_comm d a]
    have t2 : d * (b * g) = b * (d * g) := by rw [← Int.mul_assoc, Int.mul_comm d b, Int.mul_assoc]
    have t3 : b * (c * e) = b * c * e := (Int.mul_assoc b c e).symm
    rw [t1, t2] at hlin
    rw [t3] at hlin2
    omega
  have hdf : (a * d - b * c) * f = -b := by
    have hlin := congrArg (fun x => d * x) h12
    have hlin2 := congrArg (fun x => b * x) h22
    rw [Int.mul_add, Int.mul_zero] at hlin
    rw [Int.mul_add, Int.mul_one] at hlin2
    rw [Int.sub_mul]
    have t1 : d * (a * f) = a * d * f := by rw [← Int.mul_assoc, Int.mul_comm d a]
    have t2 : d * (b * h) = b * (d * h) := by rw [← Int.mul_assoc, Int.mul_comm d b, Int.mul_assoc]
    have t3 : b * (c * f) = b * c * f := (Int.mul_assoc b c f).symm
    rw [t1, t2] at hlin
    rw [t3] at hlin2
    omega
  have hdg : (a * d - b * c) * g = -c := by
    have hlin := congrArg (fun x => a * x) h21
    have hlin2 := congrArg (fun x => c * x) h11
    rw [Int.mul_add, Int.mul_zero] at hlin
    rw [Int.mul_add, Int.mul_one] at hlin2
    rw [Int.sub_mul]
    have t1 : a * (d * g) = a * d * g := (Int.mul_assoc a d g).symm
    have t2 : a * (c * e) = c * (a * e) := by rw [← Int.mul_assoc, Int.mul_comm a c, Int.mul_assoc]
    have t3 : c * (b * g) = b * c * g := by rw [← Int.mul_assoc, Int.mul_comm c b]
    rw [t1, t2] at hlin
    rw [t3] at hlin2
    omega
  have hdh : (a * d - b * c) * h = a := by
    have hlin := congrArg (fun x => a * x) h22
    have hlin2 := congrArg (fun x => c * x) h12
    rw [Int.mul_add, Int.mul_one] at hlin
    rw [Int.mul_add, Int.mul_zero] at hlin2
    rw [Int.sub_mul]
    have t1 : a * (d * h) = a * d * h := (Int.mul_assoc a d h).symm
    have t2 : a * (c * f) = c * (a * f) := by rw [← Int.mul_assoc, Int.mul_comm a c, Int.mul_assoc]
    have t3 : c * (b * h) = b * c * h := by rw [← Int.mul_assoc, Int.mul_comm c b]
    rw [t1, t2] at hlin
    rw [t3] at hlin2
    omega
  let D := a * d - b * c
  have hcancel : ∀ x y : Int, D * x = D * y → x = y := by
    intro x y hxy
    have hmul := congrArg (fun z => (e * h - f * g) * z) hxy
    rw [← Int.mul_assoc, ← Int.mul_assoc, Int.mul_comm (e * h - f * g) D, hdet, Int.one_mul, Int.one_mul] at hmul
    exact hmul
  refine ⟨hcancel _ _ ?_, hcancel _ _ ?_, hcancel _ _ ?_, hcancel _ _ ?_⟩
  · rw [Int.mul_add, ← Int.mul_assoc, ← Int.mul_assoc, hde, hdf, Int.mul_one, Int.neg_mul,
        Int.mul_comm d a]
    dsimp only [D]; omega
  · rw [Int.mul_add, ← Int.mul_assoc, ← Int.mul_assoc, hde, hdf, Int.mul_zero, Int.neg_mul,
        Int.mul_comm d b]
    omega
  · rw [Int.mul_add, ← Int.mul_assoc, ← Int.mul_assoc, hdg, hdh, Int.mul_zero, Int.neg_mul,
        Int.mul_comm c a]
    omega
  · rw [Int.mul_add, ← Int.mul_assoc, ← Int.mul_assoc, hdg, hdh, Int.mul_one, Int.neg_mul,
        Int.mul_comm c b]
    dsimp only [D]; omega

#print axioms non_df_yields_idempotent_and_zero_divisor
#print axioms domain_implies_df_and_trivial_idempotents
#print axioms mat2_int_directly_finite

end KaplanskyDirectFiniteness
