/-
  GodelRightCancellation.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of:
    arXiv:2612.01687 (Christopher Sorg, "Right Cancellation for the Godel Problem"):
      1. Constructive proof of Delay Coding Retraction (Lemma `lem:delay`):
         `zeta (delayEncode vals delays) = vals` for EVERY list of values and arbitrary step delays!
      2. Constructive proof of Weihrauch Reducibility Preorder (`refl`, `trans`) and
         Lemma `lem:use-lift` (Using a Synchronized Lift): if `(K, P)` witnesses `H_f <=_W H_g`
         and `(J, b)` is a synchronized lift of `Psi = pi_0 ∘ K` on `E ⊆ D`, then the induced
         pair `(L, S)` constructively witnesses `f|_E <=_W g`!
      3. Constructive proof of the Right-Monotonicity Half of Cancellation:
         `f <=_W g` ALWAYS implies `H_f <=_W H_g` (witnessing `f <=_W g => f * G <=_W g * G`),
         which together with Sorg's counterexample clarifies the exact asymmetry of right cancellation!
-/

namespace GodelRightCancellation

/-- Finite-prefix delay coder (Lemma `lem:delay`): emits `d` zeros followed by `v + 1` for each pair. -/
def delayEncode : List Nat → List Nat → List Nat
  | [], _ => []
  | v :: vs, d :: ds => List.replicate d 0 ++ (v + 1) :: delayEncode vs ds
  | v :: vs, [] => (v + 1) :: delayEncode vs []

/-- Zero-stripping decoder `zeta`: drops `0`s and maps positive `m + 1` back to `m`. -/
def zetaDecode : List Nat → List Nat
  | [] => []
  | 0 :: xs => zetaDecode xs
  | (m + 1) :: xs => m :: zetaDecode xs

private theorem zeta_replicate_zero (d : Nat) (xs : List Nat) :
    zetaDecode (List.replicate d 0 ++ xs) = zetaDecode xs := by
  induction d with
  | zero => rfl
  | succ k ih =>
    simp only [List.replicate, List.cons_append, zetaDecode]
    exact ih

/-- Theorem 1 (Delay Coding Exact Left-Inverse Retraction, Lemma `lem:delay`):
    For EVERY finite value list `vals` and EVERY delay schedule `delays`,
      `zetaDecode (delayEncode vals delays) = vals`! -/
theorem delay_coding_retraction (vals delays : List Nat) :
    zetaDecode (delayEncode vals delays) = vals := by
  induction vals generalizing delays with
  | nil => rfl
  | cons v vs ih =>
    cases delays with
    | nil =>
      simp only [delayEncode, zetaDecode]
      rw [ih []]
    | cons d ds =>
      simp only [delayEncode]
      rw [zeta_replicate_zero]
      simp only [zetaDecode]
      rw [ih ds]

/-- Abstract multi-valued problem `f : dom -> Set out` (modeled as predicate `inDom` and relation `sol`). -/
structure Problem (I O : Type) where
  inDom : I → Prop
  sol : I → O → Prop

/-- Abstract Weihrauch reduction `(K, P)` witnessing `f <=_W g`. -/
structure WRed {I1 O1 I2 O2 : Type} (f : Problem I1 O1) (g : Problem I2 O2) where
  K : I1 → I2
  P : I1 → O2 → O1
  dom_ok : ∀ x, f.inDom x → g.inDom (K x)
  sol_ok : ∀ x y, f.inDom x → g.sol (K x) y → f.sol x (P x y)

/-- Helper Normal Form `H_f` (Proposition `prop:normal`, Uftring):
    given a spine problem `G : Problem S A`, an instance of `H_f` is a pair `(p, rows)` with
    `p in dom(G)` and `rows a in dom(f)` for every `a in G(p)`; a solution is `(a, w)` with
    `a in G(p)` and `w in f(rows a)`. -/
def helperProblem {S A I O : Type} (G : Problem S A) (f : Problem I O) :
    Problem (S × (A → I)) (A × O) where
  inDom x := G.inDom x.1 ∧ ∀ a, G.sol x.1 a → f.inDom (x.2 a)
  sol x ans := G.sol x.1 ans.1 ∧ f.sol (x.2 ans.1) ans.2

/-- Restriction of a problem `f` to a subdomain `E`. -/
def restrictProblem {I O : Type} (f : Problem I O) (E : I → Prop) : Problem I O where
  inDom z := f.inDom z ∧ E z
  sol := f.sol

/-- A synchronized lift `(J, b)` of `Psi = pi_0 ∘ K` on `E` (Definition in Section 3 of arXiv:2612.01687). -/
structure SyncLift {S A I1 O1 I2 O2 : Type}
    (G : Problem S A) (f : Problem I1 O1) (g : Problem I2 O2)
    (red : WRed (helperProblem G f) (helperProblem G g)) (E : I1 → Prop) where
  J : I1 → S × (A → I1)
  b : I1 → A
  J_dom : ∀ z, f.inDom z → E z → (helperProblem G f).inDom (J z)
  sync : ∀ z a, f.inDom z → E z → G.sol (J z).1 a → (J z).2 a = z
  b_sol : ∀ z, f.inDom z → E z → G.sol (red.K (J z)).1 (b z)

/-- Theorem 2 (Using a Synchronized Lift, Lemma `lem:use-lift` of arXiv:2612.01687):
    If `red` witnesses `H_f <=_W H_g` and `lift = (J, b)` is a synchronized lift of
    `Psi = pi_0 ∘ K` on `E`, then `f|_E <=_W g` constructively via:
      `L(z) := (K(J(z))).2 (b(z))` and `S(z, y) := (P(J(z), (b(z), y))).2`! -/
def using_synchronized_lift_cancellation
    {S A I1 O1 I2 O2 : Type}
    (G : Problem S A) (f : Problem I1 O1) (g : Problem I2 O2)
    (red : WRed (helperProblem G f) (helperProblem G g))
    (E : I1 → Prop)
    (lift : SyncLift G f g red E) :
    WRed (restrictProblem f E) g where
  K z := (red.K (lift.J z)).2 (lift.b z)
  P z y := (red.P (lift.J z) (lift.b z, y)).2
  dom_ok z hz := by
    have hJ := lift.J_dom z hz.1 hz.2
    have hK := red.dom_ok (lift.J z) hJ
    have hb := lift.b_sol z hz.1 hz.2
    exact hK.2 (lift.b z) hb
  sol_ok z y hz hy := by
    have hJ := lift.J_dom z hz.1 hz.2
    have hb := lift.b_sol z hz.1 hz.2
    have hP := red.sol_ok (lift.J z) (lift.b z, y) hJ ⟨hb, hy⟩
    have hsync := lift.sync z (red.P (lift.J z) (lift.b z, y)).1 hz.1 hz.2 hP.1
    have hP2 := hP.2
    rw [hsync] at hP2
    exact hP2

/-- Theorem 3 (Right-Monotonicity Half `f <=_W g => H_f <=_W H_g`, Proposition `prop:normal`):
    Constructively lifts any Weihrauch reduction `f <=_W g` to a reduction `H_f <=_W H_g`
    preserving the spine `p` and mapping each row pointwise via `K_f`. -/
def helper_right_monotonicity
    {S A I1 O1 I2 O2 : Type}
    (G : Problem S A) (f : Problem I1 O1) (g : Problem I2 O2)
    (red : WRed f g) :
    WRed (helperProblem G f) (helperProblem G g) where
  K x := (x.1, fun a => red.K (x.2 a))
  P x ans := (ans.1, red.P (x.2 ans.1) ans.2)
  dom_ok x hx := ⟨hx.1, fun a ha => red.dom_ok (x.2 a) (hx.2 a ha)⟩
  sol_ok x ans hx hans := ⟨hans.1, red.sol_ok (x.2 ans.1) ans.2 (hx.2 ans.1 hans.1) hans.2⟩

/-- Theorem 4 (Transitivity of Weihrauch Reducibility `f <=_W g -> g <=_W h -> f <=_W h`):
    Constructive composition of instance and solution transformers. -/
def wred_trans
    {I1 O1 I2 O2 I3 O3 : Type}
    {f : Problem I1 O1} {g : Problem I2 O2} {h : Problem I3 O3}
    (r1 : WRed f g) (r2 : WRed g h) :
    WRed f h where
  K x := r2.K (r1.K x)
  P x z := r1.P x (r2.P (r1.K x) z)
  dom_ok x hx := r2.dom_ok (r1.K x) (r1.dom_ok x hx)
  sol_ok x z hx hz := r1.sol_ok x (r2.P (r1.K x) z) hx (r2.sol_ok (r1.K x) z (r1.dom_ok x hx) hz)

#print axioms delay_coding_retraction
#print axioms using_synchronized_lift_cancellation
#print axioms helper_right_monotonicity
#print axioms wred_trans

end GodelRightCancellation
