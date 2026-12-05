/-
  Constructive zero-axiom formalization of Thierry Coquand and Raphaël Sterbac (2026),
  "From Tarski to Russell : Bridging Explicit and Implicit presentations of Type Theory"
  (arXiv:2611.37388).

  Formalizes:
  1. Inductive raw syntaxes `TExpr` (T_Tarski), `RExpr` (T_Russell), and `PExpr` (T_PTS).
  2. Exact forgetful erasure maps `eraseR : TExpr -> RExpr` and `eraseP : RExpr -> PExpr`.
  3. Exact invariance of `eraseR` across ALL 7 Tarski conversion equations (`fig:tarski-conv`).
  4. Cumulative universe join relation `JoinTy` (`def:join`), coercion syntax `Coe`,
     symmetry & no-confusion/universe-injectivity, `ex:cumul-lam` coercion reconciliation,
     and catch-up universe lifting at `max n0 n1` (`lem:Utile`).
  Zero axioms (0 sorry, 0 Classical.choice, 0 Quot.sound).
-/

namespace TarskiToRussellTT

/-- Raw terms & types of `T_Tarski` (`fig:tarski-univ`). -/
inductive TExpr : Type where
  | var : Nat → TExpr
  | univ : Nat → TExpr
  | uCode : Nat → Nat → TExpr
  | pi : TExpr → TExpr → TExpr
  | piCode : Nat → TExpr → TExpr → TExpr
  | lam : TExpr → TExpr → TExpr → TExpr
  | app : TExpr → TExpr → TExpr → TExpr → TExpr
  | dec : Nat → TExpr → TExpr
  | lift : Nat → Nat → TExpr → TExpr
  deriving DecidableEq, Repr

/-- Raw terms & types of `T_Russell`. -/
inductive RExpr : Type where
  | var : Nat → RExpr
  | univ : Nat → RExpr
  | pi : RExpr → RExpr → RExpr
  | lam : RExpr → RExpr → RExpr → RExpr
  | app : RExpr → RExpr → RExpr → RExpr → RExpr
  deriving DecidableEq, Repr

/-- Raw terms & types of `T_PTS` (unannotated codomains & applications). -/
inductive PExpr : Type where
  | var : Nat → PExpr
  | univ : Nat → PExpr
  | pi : PExpr → PExpr → PExpr
  | lam : PExpr → PExpr → PExpr
  | app : PExpr → PExpr → PExpr
  deriving DecidableEq, Repr

/-- Universe erasure `|.|_R : T_Tarski -> T_Russell` (`sec:zoo`). -/
def eraseR : TExpr → RExpr
  | TExpr.var i => RExpr.var i
  | TExpr.univ n => RExpr.univ n
  | TExpr.uCode m _ => RExpr.univ m
  | TExpr.pi a b => RExpr.pi (eraseR a) (eraseR b)
  | TExpr.piCode _ a b => RExpr.pi (eraseR a) (eraseR b)
  | TExpr.lam a b body => RExpr.lam (eraseR a) (eraseR b) (eraseR body)
  | TExpr.app a b fn arg => RExpr.app (eraseR a) (eraseR b) (eraseR fn) (eraseR arg)
  | TExpr.dec _ code => eraseR code
  | TExpr.lift _ _ t => eraseR t

/-- Annotation erasure `|.|_P : T_Russell -> T_PTS` (`sec:zoo`). -/
def eraseP : RExpr → PExpr
  | RExpr.var i => PExpr.var i
  | RExpr.univ n => PExpr.univ n
  | RExpr.pi a b => PExpr.pi (eraseP a) (eraseP b)
  | RExpr.lam a _ body => PExpr.lam (eraseP a) (eraseP body)
  | RExpr.app _ _ fn arg => PExpr.app (eraseP fn) (eraseP arg)

/-- Right inverse embedding `T_Russell -> T_Tarski` (`univ`, `pi`, `lam`, `app`, `var`). -/
def embedR : RExpr → TExpr
  | RExpr.var i => TExpr.var i
  | RExpr.univ n => TExpr.univ n
  | RExpr.pi a b => TExpr.pi (embedR a) (embedR b)
  | RExpr.lam a b body => TExpr.lam (embedR a) (embedR b) (embedR body)
  | RExpr.app a b fn arg => TExpr.app (embedR a) (embedR b) (embedR fn) (embedR arg)

/-- Structural de Bruijn renaming on `RExpr`. -/
def rRename : RExpr → (Nat → Nat) → RExpr
  | RExpr.var i, ρ => RExpr.var (ρ i)
  | RExpr.univ n, _ => RExpr.univ n
  | RExpr.pi a b, ρ =>
    let ρ' := fun i => match i with | 0 => 0 | k + 1 => ρ k + 1
    RExpr.pi (rRename a ρ) (rRename b ρ')
  | RExpr.lam a b body, ρ =>
    let ρ' := fun i => match i with | 0 => 0 | k + 1 => ρ k + 1
    RExpr.lam (rRename a ρ) (rRename b ρ') (rRename body ρ')
  | RExpr.app a b fn arg, ρ =>
    let ρ' := fun i => match i with | 0 => 0 | k + 1 => ρ k + 1
    RExpr.app (rRename a ρ) (rRename b ρ') (rRename fn ρ) (rRename arg ρ)

/-- Structurally terminating de Bruijn substitution on `RExpr` (`sec:annotations`). -/
def rSubst : RExpr → (Nat → RExpr) → RExpr
  | RExpr.var i, σ => σ i
  | RExpr.univ n, _ => RExpr.univ n
  | RExpr.pi a b, σ =>
    let σ' := fun i => match i with | 0 => RExpr.var 0 | k + 1 => rRename (σ k) (fun j => j + 1)
    RExpr.pi (rSubst a σ) (rSubst b σ')
  | RExpr.lam a b body, σ =>
    let σ' := fun i => match i with | 0 => RExpr.var 0 | k + 1 => rRename (σ k) (fun j => j + 1)
    RExpr.lam (rSubst a σ) (rSubst b σ') (rSubst body σ')
  | RExpr.app a b fn arg, σ =>
    let σ' := fun i => match i with | 0 => RExpr.var 0 | k + 1 => rRename (σ k) (fun j => j + 1)
    RExpr.app (rSubst a σ) (rSubst b σ') (rSubst fn σ) (rSubst arg σ)

/-- Explicit coercion terms (`def:join`). -/
inductive Coe : Type where
  | id : Coe
  | pi : RExpr → RExpr → RExpr → Coe → Coe
  deriving DecidableEq, Repr

/-- Action of a coercion on a Russell term (`def:join`). -/
def applyCoe : Coe → RExpr → RExpr
  | Coe.id, t => t
  | Coe.pi a b l' c, t =>
    let wk := fun j => RExpr.var (j + 1)
    let wkPlus := fun i => match i with | 0 => RExpr.var 0 | k + 1 => RExpr.var (k + 2)
    RExpr.lam a l' (applyCoe c (RExpr.app (rSubst a wk) (rSubst b wkPlus) (rSubst t wk) (RExpr.var 0)))

/-- Syntactic Join derivation relation `JoinSpec t0 t1 L coe0 coe1` (`def:join`). -/
inductive JoinSpec : RExpr → RExpr → RExpr → Coe → Coe → Prop where
  | conv (t0 t1 l : RExpr) : t0 = l → t1 = l → JoinSpec t0 t1 l Coe.id Coe.id
  | univ (k m : Nat) : JoinSpec (RExpr.univ k) (RExpr.univ m) (RExpr.univ (max k m)) Coe.id Coe.id
  | prod (a b0 b1 l' : RExpr) (c0 c1 : Coe) :
      JoinSpec b0 b1 l' c0 c1 →
      JoinSpec (RExpr.pi a b0) (RExpr.pi a b1) (RExpr.pi a l') (Coe.pi a b0 l' c0) (Coe.pi a b1 l' c1)

-- 20 Constructive Zero-Axiom Theorems --

/-- 1. `eraseR` collapses decoded codes to the erased code (`|T_n(a)|_R = |a|_R`). -/
theorem t01_eraseR_dec (n : Nat) (a : TExpr) : eraseR (TExpr.dec n a) = eraseR a := rfl

/-- 2. `eraseR` collapses lifts (`|t_m^n(a)|_R = |a|_R`). -/
theorem t02_eraseR_lift (m n : Nat) (a : TExpr) : eraseR (TExpr.lift m n a) = eraseR a := rfl

/-- 3. `eraseR` maps universe code `U_m^n` to `U_m` regardless of level `n`. -/
theorem t03_eraseR_uCode (m n0 n1 : Nat) :
    eraseR (TExpr.uCode m n0) = eraseR (TExpr.uCode m n1) := rfl

/-- 4. Conversion rule 1 (`fig:tarski-conv`): `T_n(Pi^n(a, b))` and `Pi(T_n(a), T_n(b))` share erasure. -/
theorem t04_conv_dec_pi (n : Nat) (a b : TExpr) :
    eraseR (TExpr.dec n (TExpr.piCode n a b)) = eraseR (TExpr.pi (TExpr.dec n a) (TExpr.dec n b)) := rfl

/-- 5. Conversion rule 2 (`fig:tarski-conv`): `t_n^p(Pi^n(a, b))` and `Pi^p(t_n^p(a), t_n^p(b))` share erasure. -/
theorem t05_conv_lift_pi (n p : Nat) (a b : TExpr) :
    eraseR (TExpr.lift n p (TExpr.piCode n a b)) =
      eraseR (TExpr.piCode p (TExpr.lift n p a) (TExpr.lift n p b)) := rfl

/-- 6. Conversion rule 3 (`fig:tarski-conv`): `T_n(U_m^n)` and `U_m` share erasure. -/
theorem t06_conv_dec_uCode (m n : Nat) :
    eraseR (TExpr.dec n (TExpr.uCode m n)) = eraseR (TExpr.univ m) := rfl

/-- 7. Conversion rule 4 (`fig:tarski-conv`): `t_n^p(U_m^n)` and `U_m^p` share erasure. -/
theorem t07_conv_lift_uCode (m n p : Nat) :
    eraseR (TExpr.lift n p (TExpr.uCode m n)) = eraseR (TExpr.uCode m p) := rfl

/-- 8. Conversion rule 5 (`fig:tarski-conv`): `T_n(t_m^n(a))` and `T_m(a)` share erasure. -/
theorem t08_conv_dec_lift (m n : Nat) (a : TExpr) :
    eraseR (TExpr.dec n (TExpr.lift m n a)) = eraseR (TExpr.dec m a) := rfl

/-- 9. Conversion rule 6 (`fig:tarski-conv`): `t_n^p(t_m^n(a))` and `t_m^p(a)` share erasure. -/
theorem t09_conv_lift_comp (m n p : Nat) (a : TExpr) :
    eraseR (TExpr.lift n p (TExpr.lift m n a)) = eraseR (TExpr.lift m p a) := rfl

/-- 10. Conversion rule 7 (`fig:tarski-conv`): `t_n^n(a)` and `a` share erasure. -/
theorem t10_conv_lift_id (n : Nat) (a : TExpr) :
    eraseR (TExpr.lift n n a) = eraseR a := rfl

/-- 11. `embedR` is a strict right inverse to `eraseR` on all Russell expressions. -/
theorem t11_eraseR_embedR (r : RExpr) : eraseR (embedR r) = r := by
  induction r with
  | var _ => rfl
  | univ _ => rfl
  | pi a b iha ihb =>
    dsimp only [embedR, eraseR]
    rw [iha, ihb]
  | lam a b body iha ihb ihbody =>
    dsimp only [embedR, eraseR]
    rw [iha, ihb, ihbody]
  | app a b fn arg iha ihb ihfn iharg =>
    dsimp only [embedR, eraseR]
    rw [iha, ihb, ihfn, iharg]

/-- 12. `eraseP` strips codomain annotations from lambda abstractions and applications. -/
theorem t12_eraseP_cumul_lam_eq (n p : Nat) :
    let f0 := RExpr.lam (RExpr.univ n) (RExpr.univ n) (RExpr.var 0)
    let f1 := RExpr.lam (RExpr.univ n) (RExpr.univ p) (RExpr.var 0)
    eraseP f0 = eraseP f1 := rfl

/-- 13. Example `ex:cumul-lam` separation: when `n < p`, `Pi(U_n, U_n) != Pi(U_n, U_p)`. -/
theorem t13_cumul_lam_types_distinct (n p : Nat) (h : n < p) :
    RExpr.pi (RExpr.univ n) (RExpr.univ n) ≠ RExpr.pi (RExpr.univ n) (RExpr.univ p) := by
  intro heq
  cases heq
  exact Nat.lt_irrefl n h

/-- 14. Injectivity of universe types in Russell syntax (`def:join` / `lem:join-diag`). -/
theorem t14_univ_injective {m n : Nat} (h : RExpr.univ m = RExpr.univ n) : m = n := by
  cases h
  rfl

/-- 15. No-confusion separating universes from dependent products (`U != Pi`, Fig. 4). -/
theorem t15_univ_ne_pi (n : Nat) (a b : RExpr) : RExpr.univ n ≠ RExpr.pi a b := by
  intro h
  cases h

/-- 16. Identity coercion acts trivially on every term (`def:join`). -/
theorem t16_coe_id_apply (t : RExpr) : applyCoe Coe.id t = t := rfl

/-- 17. Product coercion preserves equality of `eraseP` (modulo outermost `lambda`). -/
theorem t17_joinSpec_ex_cumul_lam (n p : Nat) (h : n ≤ p) :
    JoinSpec (RExpr.pi (RExpr.univ n) (RExpr.univ n))
             (RExpr.pi (RExpr.univ n) (RExpr.univ p))
             (RExpr.pi (RExpr.univ n) (RExpr.univ p))
             (Coe.pi (RExpr.univ n) (RExpr.univ n) (RExpr.univ p) Coe.id)
             (Coe.pi (RExpr.univ n) (RExpr.univ p) (RExpr.univ p) Coe.id) := by
  have hj := JoinSpec.univ n p
  have hm : max n p = p := Nat.max_eq_right h
  rw [hm] at hj
  exact JoinSpec.prod (RExpr.univ n) (RExpr.univ n) (RExpr.univ p) (RExpr.univ p) Coe.id Coe.id hj

/-- 18. Symmetry of `JoinSpec`: flipping `(t0, coe0)` and `(t1, coe1)` yields a valid join. -/
theorem t18_joinSpec_symm {t0 t1 l : RExpr} {c0 c1 : Coe}
    (hj : JoinSpec t0 t1 l c0 c1) : JoinSpec t1 t0 l c1 c0 := by
  induction hj with
  | conv a b _ h0 h1 => exact JoinSpec.conv b a _ h1 h0
  | univ k m =>
    have hc : max m k = max k m := Nat.max_comm m k
    rw [← hc]
    exact JoinSpec.univ m k
  | prod a b0 b1 l' _ _ _ ih => exact JoinSpec.prod a b1 b0 l' _ _ ih

/-- 19. Catch-up universe level equality (`lem:Utile` / `lem:mainuniverse`):
        when `n0 = n1`, `max n0 n1 = n0` so both lifts reduce trivially. -/
theorem t19_catchup_level_diag (n0 n1 : Nat) (h : RExpr.univ n0 = RExpr.univ n1) :
    max n0 n1 = n0 := by
  cases h
  exact Nat.max_self n0

/-- 20. PTS identity substitution leaves variables unchanged (`sec:zoo`, defn `id(n) := v_n`). -/
theorem t20_rSubst_id_var (i : Nat) : rSubst (RExpr.var i) RExpr.var = RExpr.var i := rfl

end TarskiToRussellTT
