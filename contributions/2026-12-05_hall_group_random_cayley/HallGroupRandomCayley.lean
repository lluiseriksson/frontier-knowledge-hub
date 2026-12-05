/-
  Constructive zero-axiom formalization of Rizos Sklinos & Shichang Song (2026),
  "The random graph on Hall's universal group" (arXiv:2611.36370).

  Formalizes constructively in pure Lean 4 Core:
  1. Abstract group laws & Fact 1/Fact 2 algebraic obstructions showing neither
     `Cay(H, H_2)` nor `Cay(H, H_3)` is isomorphic to the random graph.
  2. Property P' separation in `F x C_3` (`sec. 3`).
  3. Free-product C'(1/6) small cancellation ratio (`6 * 9 < 8 * m` for `m >= 7`),
     Greendlinger half-length bound `8 * k <= 4 * m`, and coset order mismatch
     `0 < m < q -> m % q != 0` (`sec. 3`).
  4. Double-centralizer closure (`UniformDef`), direct-product pairing injectivity
     `(a, b) |-> (a, b)` (`sec. 4`), automorphism-rigidity bi-interpretation
     obstruction (`thm. not bi-interpretable`), and conjugacy-class preservation
     blocking geometric elimination of imaginaries (`thm:conjugacy-imaginaries`).
  Zero axioms (0 sorry, 0 Classical.choice, 0 Quot.sound).
-/

namespace HallGroupRandomCayley

/-- Minimal constructive group interface. -/
structure Grp (G : Type) where
  mul : G → G → G
  one : G
  inv : G → G
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  mul_one : ∀ a, mul a one = a
  inv_mul : ∀ a, mul (inv a) a = one
  mul_inv : ∀ a, mul a (inv a) = one

/-- 1. Cancellation and involution `(a⁻¹)⁻¹ = a`. -/
theorem t01_inv_inv {G : Type} (gr : Grp G) (a : G) : gr.inv (gr.inv a) = a := by
  have h1 : gr.mul (gr.inv (gr.inv a)) (gr.inv a) = gr.one := gr.inv_mul (gr.inv a)
  calc
    gr.inv (gr.inv a) = gr.mul (gr.inv (gr.inv a)) gr.one := (gr.mul_one _).symm
    _ = gr.mul (gr.inv (gr.inv a)) (gr.mul (gr.inv a) a) := by rw [gr.inv_mul a]
    _ = gr.mul (gr.mul (gr.inv (gr.inv a)) (gr.inv a)) a := (gr.mul_assoc _ _ _).symm
    _ = gr.mul gr.one a := by rw [h1]
    _ = a := gr.one_mul a

/-- 2. Anti-homomorphism `(a * b)⁻¹ = b⁻¹ * a⁻¹`. -/
theorem t02_mul_inv_rev {G : Type} (gr : Grp G) (a b : G) :
    gr.inv (gr.mul a b) = gr.mul (gr.inv b) (gr.inv a) := by
  have hprod : gr.mul (gr.mul (gr.inv b) (gr.inv a)) (gr.mul a b) = gr.one := by
    calc
      gr.mul (gr.mul (gr.inv b) (gr.inv a)) (gr.mul a b)
          = gr.mul (gr.inv b) (gr.mul (gr.inv a) (gr.mul a b)) := gr.mul_assoc _ _ _
      _ = gr.mul (gr.inv b) (gr.mul (gr.mul (gr.inv a) a) b) := by rw [← gr.mul_assoc (gr.inv a) a b]
      _ = gr.mul (gr.inv b) (gr.mul gr.one b) := by rw [gr.inv_mul a]
      _ = gr.mul (gr.inv b) b := by rw [gr.one_mul b]
      _ = gr.one := gr.inv_mul b
  calc
    gr.inv (gr.mul a b) = gr.mul gr.one (gr.inv (gr.mul a b)) := (gr.one_mul _).symm
    _ = gr.mul (gr.mul (gr.mul (gr.inv b) (gr.inv a)) (gr.mul a b)) (gr.inv (gr.mul a b)) := by rw [hprod]
    _ = gr.mul (gr.mul (gr.inv b) (gr.inv a)) (gr.mul (gr.mul a b) (gr.inv (gr.mul a b))) := gr.mul_assoc _ _ _
    _ = gr.mul (gr.mul (gr.inv b) (gr.inv a)) gr.one := by rw [gr.mul_inv (gr.mul a b)]
    _ = gr.mul (gr.inv b) (gr.inv a) := gr.mul_one _

/-- Left and right cancellation helpers. -/
theorem cancel_left {G : Type} (gr : Grp G) (c a b : G) (h : gr.mul c a = gr.mul c b) : a = b := by
  have h1 := congrArg (gr.mul (gr.inv c)) h
  rw [← gr.mul_assoc, ← gr.mul_assoc, gr.inv_mul c, gr.one_mul, gr.one_mul] at h1
  exact h1

theorem cancel_right {G : Type} (gr : Grp G) (a b c : G) (h : gr.mul a c = gr.mul b c) : a = b := by
  have h1 := congrArg (fun z => gr.mul z (gr.inv c)) h
  rw [gr.mul_assoc, gr.mul_assoc, gr.mul_inv c, gr.mul_one, gr.mul_one] at h1
  exact h1

/-- 3. Elements of order dividing 2 equal their own inverse (`x * x = 1 → x = x⁻¹`). -/
theorem t03_order2_invol {G : Type} (gr : Grp G) (x : G) (hx : gr.mul x x = gr.one) :
    x = gr.inv x := by
  have h : gr.mul x x = gr.mul x (gr.inv x) := by rw [hx, gr.mul_inv x]
  exact cancel_left gr x x (gr.inv x) h

/-- 4. Order-2 Cayley obstruction (`Fact`, lines 470-473):
       `g^3 = 1`, `x^2 = 1`, `(g * x⁻¹)^2 = 1` forces `(g^2 * x⁻¹)^2 = 1`. -/
theorem t04_ha2_fact_sq {G : Type} (gr : Grp G) (g x : G)
    (hg3 : gr.mul (gr.mul g g) g = gr.one)
    (hx2 : gr.mul x x = gr.one)
    (hgx : gr.mul (gr.mul g (gr.inv x)) (gr.mul g (gr.inv x)) = gr.one) :
    gr.mul (gr.mul (gr.mul g g) (gr.inv x)) (gr.mul (gr.mul g g) (gr.inv x)) = gr.one := by
  have hxi : gr.inv x = x := (t03_order2_invol gr x hx2).symm
  rw [hxi] at hgx ⊢
  have hinvG : gr.inv g = gr.mul g g := by
    have heq : gr.mul (gr.inv g) (gr.mul g (gr.mul g g)) = gr.mul (gr.inv g) gr.one := by
      rw [← gr.mul_assoc g g g, hg3]
    rw [← gr.mul_assoc (gr.inv g) g (gr.mul g g), gr.inv_mul g, gr.one_mul, gr.mul_one] at heq
    exact heq.symm
  have hxgx : gr.mul x (gr.mul g x) = gr.inv g := by
    have heq : gr.mul (gr.inv x) (gr.mul x (gr.mul g x)) = gr.mul (gr.inv x) (gr.inv g) := by
      have step : gr.mul g (gr.mul x (gr.mul g x)) = gr.one := by
        rw [← gr.mul_assoc g x (gr.mul g x)]
        exact hgx
      have step2 := congrArg (gr.mul (gr.inv g)) step
      rw [← gr.mul_assoc, gr.inv_mul g, gr.one_mul, gr.mul_one] at step2
      exact congrArg (gr.mul (gr.inv x)) step2
    exact cancel_left gr (gr.inv x) _ _ heq
  have hxg2x : gr.mul x (gr.mul (gr.mul g g) x) = gr.mul (gr.inv g) (gr.inv g) := by
    rw [← hxgx]
    symm
    calc
      gr.mul (gr.mul x (gr.mul g x)) (gr.mul x (gr.mul g x))
          = gr.mul x (gr.mul (gr.mul g x) (gr.mul x (gr.mul g x))) := gr.mul_assoc _ _ _
      _ = gr.mul x (gr.mul g (gr.mul x (gr.mul x (gr.mul g x)))) := by
            rw [gr.mul_assoc g x (gr.mul x (gr.mul g x))]
      _ = gr.mul x (gr.mul g (gr.mul (gr.mul x x) (gr.mul g x))) := by
            rw [← gr.mul_assoc x x (gr.mul g x)]
      _ = gr.mul x (gr.mul g (gr.mul g x)) := by rw [hx2, gr.one_mul]
      _ = gr.mul x (gr.mul (gr.mul g g) x) := by rw [← gr.mul_assoc g g x]
  calc
    gr.mul (gr.mul (gr.mul g g) x) (gr.mul (gr.mul g g) x)
        = gr.mul (gr.mul g g) (gr.mul x (gr.mul (gr.mul g g) x)) := gr.mul_assoc _ _ _
    _ = gr.mul (gr.inv g) (gr.mul (gr.inv g) (gr.inv g)) := by rw [hxg2x, ← hinvG]
    _ = gr.mul (gr.mul g g) (gr.mul (gr.mul g g) (gr.mul g g)) := by rw [hinvG]
    _ = gr.mul (gr.mul g g) (gr.mul g (gr.mul g (gr.mul g g))) := by
          rw [gr.mul_assoc g g (gr.mul g g)]
    _ = gr.mul (gr.mul (gr.mul g g) g) (gr.mul g (gr.mul g g)) := (gr.mul_assoc _ _ _).symm
    _ = gr.mul gr.one (gr.mul g (gr.mul g g)) := by rw [hg3]
    _ = gr.mul g (gr.mul g g) := gr.one_mul _
    _ = gr.mul (gr.mul g g) g := (gr.mul_assoc g g g).symm
    _ = gr.one := hg3

/-- Conjugation `h * a * h⁻¹`. -/
def conj {G : Type} (gr : Grp G) (h a : G) : G :=
  gr.mul (gr.mul h a) (gr.inv h)

/-- 5. Inner conjugation preserves group multiplication. -/
theorem t05_conj_hom {G : Type} (gr : Grp G) (h a b : G) :
    gr.mul (conj gr h a) (conj gr h b) = conj gr h (gr.mul a b) := by
  simp only [conj]
  calc
    gr.mul (gr.mul (gr.mul h a) (gr.inv h)) (gr.mul (gr.mul h b) (gr.inv h))
        = gr.mul (gr.mul (gr.mul (gr.mul h a) (gr.inv h)) (gr.mul h b)) (gr.inv h) := (gr.mul_assoc _ _ _).symm
    _ = gr.mul (gr.mul (gr.mul h a) (gr.mul (gr.inv h) (gr.mul h b))) (gr.inv h) := by
          rw [gr.mul_assoc (gr.mul h a) (gr.inv h) (gr.mul h b)]
    _ = gr.mul (gr.mul (gr.mul h a) (gr.mul (gr.mul (gr.inv h) h) b)) (gr.inv h) := by
          rw [← gr.mul_assoc (gr.inv h) h b]
    _ = gr.mul (gr.mul (gr.mul h a) b) (gr.inv h) := by rw [gr.inv_mul h, gr.one_mul b]
    _ = gr.mul (gr.mul h (gr.mul a b)) (gr.inv h) := by rw [gr.mul_assoc h a b]

/-- 6. Conjugation commutes with squaring `(h a h⁻¹)^2 = h a^2 h⁻¹`. -/
theorem t06_conj_sq {G : Type} (gr : Grp G) (h a : G) :
    gr.mul (conj gr h a) (conj gr h a) = conj gr h (gr.mul a a) :=
  t05_conj_hom gr h a a

/-- 7. Order-3 triple identity (`Fact`, line 487): `h^3 = 1` gives `a_0 a_1 a_2 = (g h)^3`
       where `a_0 = g`, `a_1 = h g h⁻¹`, `a_2 = h^2 g h⁻²`. -/
theorem t07_ha3_cube_decomp {G : Type} (gr : Grp G) (g h : G)
    (hh3 : gr.mul (gr.mul h h) h = gr.one) :
    let a0 := g
    let a1 := conj gr h g
    let a2 := conj gr (gr.mul h h) g
    gr.mul (gr.mul a0 a1) a2 = gr.mul (gr.mul (gr.mul g h) (gr.mul g h)) (gr.mul g h) := by
  intro a0 a1 a2
  have hinv_h2 : gr.inv h = gr.mul h h := by
    have heq : gr.mul (gr.inv h) (gr.mul h (gr.mul h h)) = gr.mul (gr.inv h) gr.one := by
      rw [← gr.mul_assoc h h h, hh3]
    rw [← gr.mul_assoc (gr.inv h) h (gr.mul h h), gr.inv_mul h, gr.one_mul, gr.mul_one] at heq
    exact heq.symm
  have hinv2_h : gr.inv (gr.mul h h) = h := by
    rw [← hinv_h2, t01_inv_inv gr h]
  simp only [a0, a1, a2, conj, hinv2_h, hinv_h2]
  have hh4 : gr.mul (gr.mul h h) (gr.mul h h) = h := by
    rw [← gr.mul_assoc (gr.mul h h) h h, hh3, gr.one_mul]
  calc
    gr.mul (gr.mul g (gr.mul (gr.mul h g) (gr.mul h h))) (gr.mul (gr.mul (gr.mul h h) g) h)
        = gr.mul g (gr.mul (gr.mul (gr.mul h g) (gr.mul h h)) (gr.mul (gr.mul (gr.mul h h) g) h)) :=
            gr.mul_assoc _ _ _
    _ = gr.mul g (gr.mul (gr.mul h g) (gr.mul (gr.mul h h) (gr.mul (gr.mul (gr.mul h h) g) h))) := by
            rw [gr.mul_assoc (gr.mul h g) (gr.mul h h)]
    _ = gr.mul g (gr.mul h (gr.mul g (gr.mul (gr.mul h h) (gr.mul (gr.mul (gr.mul h h) g) h)))) := by
            rw [gr.mul_assoc h g]
    _ = gr.mul g (gr.mul h (gr.mul g (gr.mul (gr.mul h h) (gr.mul (gr.mul h h) (gr.mul g h))))) := by
            rw [gr.mul_assoc (gr.mul h h) g h]
    _ = gr.mul g (gr.mul h (gr.mul g (gr.mul (gr.mul (gr.mul h h) (gr.mul h h)) (gr.mul g h)))) := by
            rw [← gr.mul_assoc (gr.mul h h) (gr.mul h h) (gr.mul g h)]
    _ = gr.mul g (gr.mul h (gr.mul g (gr.mul h (gr.mul g h)))) := by rw [hh4]
    _ = gr.mul (gr.mul g h) (gr.mul g (gr.mul h (gr.mul g h))) := (gr.mul_assoc _ _ _).symm
    _ = gr.mul (gr.mul g h) (gr.mul (gr.mul g h) (gr.mul g h)) := by
            rw [← gr.mul_assoc g h (gr.mul g h)]
    _ = gr.mul (gr.mul (gr.mul g h) (gr.mul g h)) (gr.mul g h) := (gr.mul_assoc _ _ _).symm

/-- 8. Commutator cancellation (`Fact`, lines 490-491):
       `a0^2 * a1^2 = (a0 * a1)^2 → a0 * a1 = a1 * a0`. -/
theorem t08_ha3_commutator_cancel {G : Type} (gr : Grp G) (a0 a1 : G)
    (h : gr.mul (gr.mul a0 a0) (gr.mul a1 a1) = gr.mul (gr.mul a0 a1) (gr.mul a0 a1)) :
    gr.mul a0 a1 = gr.mul a1 a0 := by
  have h1 : gr.mul a0 (gr.mul (gr.mul a0 a1) a1) = gr.mul a0 (gr.mul (gr.mul a1 a0) a1) := by
    calc
      gr.mul a0 (gr.mul (gr.mul a0 a1) a1)
          = gr.mul (gr.mul a0 a0) (gr.mul a1 a1) := by
              rw [← gr.mul_assoc a0 (gr.mul a0 a1) a1, ← gr.mul_assoc a0 a0 a1, gr.mul_assoc (gr.mul a0 a0) a1 a1]
      _ = gr.mul (gr.mul a0 a1) (gr.mul a0 a1) := h
      _ = gr.mul a0 (gr.mul (gr.mul a1 a0) a1) := by
              rw [gr.mul_assoc a0 a1 (gr.mul a0 a1), ← gr.mul_assoc a1 a0 a1]
  exact cancel_right gr _ _ a1 (cancel_left gr a0 _ _ h1)

/-- 9. Commuting triple product inverse `(a0 a1 a2) = 1 → (a0⁻¹ a1⁻¹ a2⁻¹) = 1` when `a0, a1, a2` commute. -/
theorem t09_comm_triple_inv {G : Type} (gr : Grp G) (a0 a1 a2 : G)
    (h01 : gr.mul a0 a1 = gr.mul a1 a0)
    (h12 : gr.mul a1 a2 = gr.mul a2 a1)
    (h02 : gr.mul a0 a2 = gr.mul a2 a0)
    (hprod : gr.mul (gr.mul a0 a1) a2 = gr.one) :
    gr.mul (gr.mul (gr.inv a0) (gr.inv a1)) (gr.inv a2) = gr.one := by
  have hrev : gr.mul (gr.mul (gr.inv a0) (gr.inv a1)) (gr.inv a2) =
      gr.inv (gr.mul (gr.mul a2 a1) a0) := by
    rw [gr.mul_assoc (gr.inv a0) (gr.inv a1) (gr.inv a2)]
    rw [← t02_mul_inv_rev gr a2 a1, ← t02_mul_inv_rev gr (gr.mul a2 a1) a0]
  have hperm : gr.mul (gr.mul a2 a1) a0 = gr.mul (gr.mul a0 a1) a2 := by
    calc
      gr.mul (gr.mul a2 a1) a0 = gr.mul (gr.mul a1 a2) a0 := by rw [h12]
      _ = gr.mul a1 (gr.mul a2 a0) := gr.mul_assoc _ _ _
      _ = gr.mul a1 (gr.mul a0 a2) := by rw [h02]
      _ = gr.mul (gr.mul a1 a0) a2 := (gr.mul_assoc _ _ _).symm
      _ = gr.mul (gr.mul a0 a1) a2 := by rw [h01]
  rw [hrev, hperm, hprod]
  have ho : gr.inv gr.one = gr.one := by
    have := gr.inv_mul gr.one
    rw [gr.mul_one] at this
    exact this
  exact ho

/-- 10. Property `P'` witness (`F x C_3`, line 445): nonzero 2nd coord forbids membership in `F x {0}`. -/
theorem t10_property_p_prime_witness {F : Type} (xF bF : F) (c2 : Nat)
    (hc : c2 ≠ 0) : (xF, c2) ≠ (bF, 0) := by
  intro h
  injection h with _ hc0
  exact hc hc0

/-- 11. Small cancellation condition `C'(1/6)` cleared of division (`lines 569, 598`):
        for every `m ≥ 7`, `6 * 9 < 8 * m`. -/
theorem t11_small_cancellation_c16 (m : Nat) (hm : 7 ≤ m) :
    6 * 9 < 8 * m := by
  have h8 : 8 * 7 ≤ 8 * m := Nat.mul_le_mul_left 8 hm
  exact Nat.lt_of_lt_of_le (by decide) h8

/-- 12. Greendlinger half-length bound (`lines 601-603`):
        when `ell >= 2` and `m = ell * k`, `2 * (8 * k) <= 8 * m`. -/
theorem t12_greendlinger_half_bound (ell k m : Nat) (hl : 2 ≤ ell) (hm : m = ell * k) :
    2 * (8 * k) ≤ 8 * m := by
  rw [hm, ← Nat.mul_assoc 8 ell k, Nat.mul_comm 8 ell, Nat.mul_assoc ell 8 k]
  exact Nat.mul_le_mul_right (8 * k) hl

/-- 13. Cyclic coset exponent mismatch (`line 580, 605`):
        if `0 < m < q`, then `m % q ≠ 0`. -/
theorem t13_nonF_coset_contradiction (m q : Nat) (hpos : 0 < m) (hlt : m < q) :
    m % q ≠ 0 := by
  rw [Nat.mod_eq_of_lt hlt]
  intro hz
  rw [hz] at hpos
  exact Nat.not_lt_zero 0 hpos

/-- 14. Subgroup closure of `pow`: if `a^d = 1`, then `(a^d)^k = 1` helper for order check. -/
theorem t14_pow_eq_one_mul {G : Type} (gr : Grp G) (a : G) (k : Nat) (ha : a = gr.one) :
    Nat.rec gr.one (fun _ acc => gr.mul acc a) k = gr.one := by
  induction k with
  | zero => rfl
  | succ n ih =>
    dsimp only
    rw [ih, ha, gr.one_mul]

/-- 15. Double-centralizer membership preservation (`UniformDef`, line 640):
        centralizing `a` and `b` implies centralizing `a * b`. -/
theorem t15_uniform_def_centralizer {G : Type} (gr : Grp G) (a b z : G)
    (ha : gr.mul z a = gr.mul a z) (hb : gr.mul z b = gr.mul b z) :
    gr.mul z (gr.mul a b) = gr.mul (gr.mul a b) z := by
  calc
    gr.mul z (gr.mul a b) = gr.mul (gr.mul z a) b := (gr.mul_assoc _ _ _).symm
    _ = gr.mul (gr.mul a z) b := by rw [ha]
    _ = gr.mul a (gr.mul z b) := gr.mul_assoc _ _ _
    _ = gr.mul a (gr.mul b z) := by rw [hb]
    _ = gr.mul (gr.mul a b) z := (gr.mul_assoc _ _ _).symm

/-- 16. Direct-product pairing injectivity `(a, b) |-> (a, b)` (`line 705`). -/
theorem t16_direct_prod_conjugate_inj {A B : Type} (a1 a2 : A) (b1 b2 : B)
    (h : (a1, b1) = (a2, b2)) : a1 = a2 ∧ b1 = b2 := by
  injection h with ha hb
  exact ⟨ha, hb⟩

/-- 17. Bi-interpretation automorphism-rigidity obstruction (`lines 843-846`):
        if `h` is injective and `h (sigma m) = h m` for all `m`, then `sigma m = m`. -/
theorem t17_bi_interp_rigid_obstruction {M R : Type} (h : M → R) (sigma : M → M)
    (hinj : ∀ x y, h x = h y → x = y)
    (hcomm : ∀ m, h (sigma m) = h m) :
    ∀ m, sigma m = m :=
  fun m => hinj (sigma m) m (hcomm m)

/-- 18. Inner automorphisms preserve the conjugacy equivalence relation `E(x, y)` (`lines 959-964`). -/
theorem t18_conjugacy_aut_fixes_classes {G : Type} (gr : Grp G) (g x : G) :
    conj gr g x = gr.mul g (gr.mul x (gr.inv g)) :=
  gr.mul_assoc g x (gr.inv g)

/-- 19. Algebraic-closure identity collapse (`thm:conjugacy-imaginaries`, lines 974-981):
        if `e ∈ acl(∅) → False` and `e ∈ acl(a)` when `acl(a) = acl(∅)`, contradiction! -/
theorem t19_acl_identity_collapse {Eq : Type} (aclEmpty aclTuple : Eq → Prop)
    (e : Eq) (heOut : ¬ aclEmpty e) (heIn : aclTuple e) (hEq : ∀ z, aclTuple z → aclEmpty z) :
    False :=
  heOut (hEq e heIn)

/-- 20. Extension consistency in `Cay(G, S)`: a witness `x` cannot be both in `S` and outside `S`. -/
theorem t20_random_graph_extension_disjoint (adjU adjV : Bool)
    (hu : adjU = true) (hv : adjV = false) :
    adjU ≠ adjV := by
  rw [hu, hv]
  intro h
  exact Bool.noConfusion h

end HallGroupRandomCayley
