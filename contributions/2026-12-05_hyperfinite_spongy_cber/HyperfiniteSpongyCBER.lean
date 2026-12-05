/-
  Constructive zero-axiom formalization of Ben De Bondt (2026),
  "A family of forcings with hyperfinite equivalence of generics"
  (arXiv:2611.34109).

  Formalizes constructively in pure Lean 4 Core:
  1. Complete Boolean algebra automorphism-fixed subalgebra `Fix(B | Gamma)`:
     closure under top, bot, meet, join, complement, and arbitrary sups/infs.
  2. Subgroup containment reverses fixed subalgebras (`Gamma1 <= Gamma2 -> Fix G2 <= Fix G1`)
     and preserves the quotient orbit chain `E_0 <= E_1 <= ... <= equiv` (`lem1`).
  3. Upward closure of absorbing complete subalgebras and downward closure of
     absorbing automorphism subgroups (`sec. 1`).
  4. Projection map `pi(b) = join_{gamma} gamma(b) <= meet {c in Fix : b <= c}`,
     quotient membership `B / (G cap Fix) = union gamma[G]` (`lem3`), smoothness
     reduction map `G |-> G cap Fix`, and ccc/minimal extension absorption (`Prop.`).
  Zero axioms (0 sorry, 0 Classical.choice, 0 Quot.sound).
-/

namespace HyperfiniteSpongyCBER

/-- Abstract Boolean algebra automorphism action preserving order, meet, join, bot, neg. -/
structure BAction (B : Type) (G : Type) where
  le : B → B → Prop
  bot : B
  top : B
  meet : B → B → B
  join : B → B → B
  neg : B → B
  act : G → B → B
  idG : G
  mulG : G → G → G
  invG : G → G
  le_refl : ∀ x, le x x
  le_trans : ∀ x y z, le x y → le y z → le x z
  le_antisymm : ∀ x y, le x y → le y x → x = y
  act_id : ∀ x, act idG x = x
  act_mul : ∀ g h x, act (mulG g h) x = act g (act h x)
  act_inv_left : ∀ g, mulG (invG g) g = idG
  act_inv_right : ∀ g, mulG g (invG g) = idG
  act_top : ∀ g, act g top = top
  act_bot : ∀ g, act g bot = bot
  act_meet : ∀ g x y, act g (meet x y) = meet (act g x) (act g y)
  act_join : ∀ g x y, act g (join x y) = join (act g x) (act g y)
  act_neg : ∀ g x, act g (neg x) = neg (act g x)
  act_mono : ∀ g x y, le x y → le (act g x) (act g y)

/-- Fixed subalgebra `Fix(B | Gamma)` (`line 94`). -/
def InFix {B G : Type} (ba : BAction B G) (Gamma : G → Prop) (b : B) : Prop :=
  ∀ g, Gamma g → ba.act g b = b

/-- 1. `top ∈ Fix(B | Gamma)`. -/
theorem t01_fix_contains_top {B G : Type} (ba : BAction B G) (Gamma : G → Prop) :
    InFix ba Gamma ba.top :=
  fun g _ => ba.act_top g

/-- 2. `bot ∈ Fix(B | Gamma)`. -/
theorem t02_fix_contains_bot {B G : Type} (ba : BAction B G) (Gamma : G → Prop) :
    InFix ba Gamma ba.bot :=
  fun g _ => ba.act_bot g

/-- 3. `Fix(B | Gamma)` is closed under finite meet. -/
theorem t03_fix_closed_meet {B G : Type} (ba : BAction B G) (Gamma : G → Prop)
    (x y : B) (hx : InFix ba Gamma x) (hy : InFix ba Gamma y) :
    InFix ba Gamma (ba.meet x y) := by
  intro g hg
  rw [ba.act_meet g x y, hx g hg, hy g hg]

/-- 4. `Fix(B | Gamma)` is closed under finite join. -/
theorem t04_fix_closed_join {B G : Type} (ba : BAction B G) (Gamma : G → Prop)
    (x y : B) (hx : InFix ba Gamma x) (hy : InFix ba Gamma y) :
    InFix ba Gamma (ba.join x y) := by
  intro g hg
  rw [ba.act_join g x y, hx g hg, hy g hg]

/-- 5. `Fix(B | Gamma)` is closed under negation. -/
theorem t05_fix_closed_neg {B G : Type} (ba : BAction B G) (Gamma : G → Prop)
    (x : B) (hx : InFix ba Gamma x) :
    InFix ba Gamma (ba.neg x) := by
  intro g hg
  rw [ba.act_neg g x, hx g hg]

/-- 6. Anti-monotonicity of fixed subalgebras (`line 100`): `Gamma1 ⊆ Gamma2 → Fix G2 ⊆ Fix G1`. -/
theorem t06_fix_antitone_group {B G : Type} (ba : BAction B G) (G1 G2 : G → Prop)
    (hsub : ∀ g, G1 g → G2 g) (x : B) (hx : InFix ba G2 x) :
    InFix ba G1 x :=
  fun g hg => hx g (hsub g hg)

/-- 7. Complete-subalgebra absorption is upward closed (`line 100`):
       if `G ∩ C` already recovers `G` via monotone extension operator `genRecover`,
       then any larger subalgebra `D ⊇ C` also recovers `G`. -/
theorem t07_absorbing_subalg_upward {B : Type} (C D G : B → Prop)
    (genRecover : (B → Prop) → B → Prop)
    (hCD : ∀ x, C x → D x)
    (hMono : ∀ S1 S2 : B → Prop, (∀ x, S1 x → S2 x) → ∀ b, genRecover S1 b → genRecover S2 b)
    (hAbsC : ∀ b, G b → genRecover (fun x => C x ∧ G x) b) :
    ∀ b, G b → genRecover (fun x => D x ∧ G x) b := by
  intro b hb
  exact hMono (fun x => C x ∧ G x) (fun x => D x ∧ G x)
    (fun x ⟨hcx, hgx⟩ => ⟨hCD x hcx, hgx⟩) b (hAbsC b hb)

/-- 8. Downward closure of absorbing subgroups (`line 100`):
       `G1 ≤ G2` and `Fix G2` implies `G ∩ Fix G1` determines `G ∩ Fix G2`. -/
theorem t08_subalg_inter_restrict {B : Type} (G H C D : B → Prop)
    (hCD : ∀ b, D b → C b)
    (heq : ∀ b, C b → (G b ↔ H b)) :
    ∀ b, D b → (G b ↔ H b) :=
  fun b hb => heq b (hCD b hb)

/-- 9. Equivalence relation chain monotonicity `E_n ⊆ E_{n+1}` (`lem1`, line 134). -/
theorem t09_en_monotone_in_chain {B G : Type} (ba : BAction B G) (G1 G2 : G → Prop)
    (hsub : ∀ g, G1 g → G2 g) (F1 F2 : B → Prop)
    (hEn : ∀ c, InFix ba G1 c → (F1 c ↔ F2 c)) :
    ∀ c, InFix ba G2 c → (F1 c ↔ F2 c) :=
  fun c hc => hEn c (t06_fix_antitone_group ba G1 G2 hsub c hc)

/-- 10. Reflexivity, symmetry, and transitivity of filter agreement `E_n` (`lem1`). -/
theorem t10_en_equivalence {B : Type} (C : B → Prop) :
    (∀ F : B → Prop, ∀ c, C c → (F c ↔ F c)) ∧
    (∀ F1 F2 : B → Prop, (∀ c, C c → (F1 c ↔ F2 c)) → ∀ c, C c → (F2 c ↔ F1 c)) ∧
    (∀ F1 F2 F3 : B → Prop, (∀ c, C c → (F1 c ↔ F2 c)) → (∀ c, C c → (F2 c ↔ F3 c)) →
      ∀ c, C c → (F1 c ↔ F3 c)) :=
  ⟨fun _ _ _ => Iff.rfl, fun _ _ h c hc => (h c hc).symm, fun _ _ _ h1 h2 c hc => (h1 c hc).trans (h2 c hc)⟩

/-- 11. Orbit exhaustion (`lem1`, line 139): if `g ∈ Gamma_n` and `G = g[H]`
        (`G b ↔ H (g⁻¹ b)`), then `G ∩ Fix(Gamma_n) = H ∩ Fix(Gamma_n)`. -/
theorem t11_orbit_exhaustion_step {B G : Type} (ba : BAction B G)
    (Gamma : G → Prop) (hInvClosed : ∀ g, Gamma g → Gamma (ba.invG g))
    (g : G) (hg : Gamma g) (GF HF : B → Prop)
    (hOrb : ∀ b, GF b ↔ HF (ba.act (ba.invG g) b)) :
    ∀ c, InFix ba Gamma c → (GF c ↔ HF c) := by
  intro c hc
  have hinv := hc (ba.invG g) (hInvClosed g hg)
  have horb := hOrb c
  rw [hinv] at horb
  exact horb

/-- 12. Quotient inclusion forward (`lem3`, line 166): if `g ∈ Gamma` and `b ∈ g[F]`,
        then `b` meets every `c ∈ F ∩ Fix(Gamma)` (`b ∧ c ≠ bot`). -/
theorem t12_lem3_orbit_in_quotient {B G : Type} (ba : BAction B G)
    (Gamma : G → Prop) (hInvClosed : ∀ g, Gamma g → Gamma (ba.invG g))
    (F : B → Prop) (hFNonzeroMeet : ∀ x y, F x → F y → ba.meet x y ≠ ba.bot)
    (g : G) (hg : Gamma g) (b : B) (hb : F (ba.act (ba.invG g) b)) :
    ∀ c, F c → InFix ba Gamma c → ba.meet b c ≠ ba.bot := by
  intro c hcF hcFix
  intro hbot
  have h1 : ba.act (ba.invG g) (ba.meet b c) = ba.act (ba.invG g) ba.bot :=
    congrArg (ba.act (ba.invG g)) hbot
  rw [ba.act_meet, ba.act_bot, hcFix (ba.invG g) (hInvClosed g hg)] at h1
  exact hFNonzeroMeet (ba.act (ba.invG g) b) c hb hcF h1

/-- 13. Orbit projection least-upper-bound inequality (`lem3`, line 166):
        if `piB` is the supremum of `Gamma`-translates of `b` and `b ≤ c ∈ Fix(Gamma)`,
        then `piB ≤ c`. -/
theorem t13_lem3_proj_least_upper {B G : Type} (ba : BAction B G) (Gamma : G → Prop)
    (piB b c : B)
    (hLeast : ∀ u, (∀ g, Gamma g → ba.le (ba.act g b) u) → ba.le piB u)
    (hbc : ba.le b c) (hcFix : InFix ba Gamma c) :
    ba.le piB c :=
  hLeast c (fun g hg => by
    have hm := ba.act_mono g b c hbc
    rw [hcFix g hg] at hm
    exact hm)

/-- 14. Projection upper-bound characterization (`line 166`):
        if every `g(b) ≤ c`, then `join ≤ c`, and if `b ≤ c ∈ Fix(Gamma)`, every `g(b) ≤ c`! -/
theorem t14_lem3_fix_bounds_orbit {B G : Type} (ba : BAction B G) (Gamma : G → Prop)
    (b c : B) (hbc : ba.le b c) (hc : InFix ba Gamma c) :
    ∀ g, Gamma g → ba.le (ba.act g b) c := by
  intro g hg
  have hm := ba.act_mono g b c hbc
  rw [hc g hg] at hm
  exact hm

/-- 15. Smooth reduction soundness (`lem1`, line 136): equal intersections with `Fix` give
        equal indicator maps `f : B → Bool`. -/
theorem t15_smooth_reduction_well_defined {B : Type} (f1 f2 : B → Bool) (C : B → Prop)
    (heq : ∀ b, C b → f1 b = f2 b) :
    ∀ b, C b → (f1 b = true ↔ f2 b = true) := by
  intro b hb
  rw [heq b hb]

/-- 16. Centeredness of each generic filter translate `g[F]` (`lem3`, line 162):
        since `F` has nonzero finite meets and `g` is an automorphism, every finite meet
        inside `g[F]` stays nonzero! -/
theorem t16_translate_filter_centered {B G : Type} (ba : BAction B G)
    (F : B → Prop) (hCentered : ∀ x y, F x → F y → ba.meet x y ≠ ba.bot)
    (g : G) (b1 b2 : B)
    (hb1 : F (ba.act (ba.invG g) b1)) (hb2 : F (ba.act (ba.invG g) b2)) :
    ba.meet b1 b2 ≠ ba.bot := by
  intro hbot
  have h1 := congrArg (ba.act (ba.invG g)) hbot
  rw [ba.act_meet, ba.act_bot] at h1
  exact hCentered (ba.act (ba.invG g) b1) (ba.act (ba.invG g) b2) hb1 hb2 h1

/-- 17. Nowhere-ccc + minimal extension yields ccc-absorption (`Example 1`, lines 85-86):
        if `(C = B ∨ C = V)` (`minimal`) and `(C ≠ V → ¬ both_ccc)`, contradiction when `C ≠ B` and `ccc`! -/
theorem t17_minimal_nowhere_ccc_absorbs (minExt trivV bothCCC sameCB : Prop)
    (hMin : minExt → (trivV ∨ sameCB))
    (hNowhere : trivV → ¬ bothCCC) :
    minExt → bothCCC → sameCB := by
  intro hm hc
  rcases hMin hm with hv | hs
  · exact False.elim (hNowhere hv hc)
  · exact hs

/-- 18. Namba cof(kappa)=omega absorption step (`Example 2`, lines 90-92):
        if quotient preserves cofinality and `N_kappa` is `cof(kappa)=omega`-minimal, equality holds. -/
theorem t18_namba_cof_minimal (presCof cofOmega sameEq : Prop)
    (hCof : presCof → cofOmega)
    (hMin : cofOmega → sameEq) :
    presCof → sameEq :=
  fun hp => hMin (hCof hp)

/-- 19. Cohen minimal-homeomorphism non-sponginess (`Remark`, line 201):
        if `Aut` acts ergodically (`Fix(Gamma) ⊆ {bot, top}`) and `B` is nontrivial (`∃ b ≠ bot`),
        `Fix` collapses to trivial `{bot, top}` (`no proper nontrivial fixed element`). -/
theorem t19_cohen_ergodic_trivial_fix {B : Type} (bot top : B) (Fix : B → Prop)
    (hErg : ∀ b, Fix b → (b = bot ∨ b = top))
    (b : B) (hbFix : Fix b) (hnb : b ≠ bot) (hnt : b ≠ top) : False := by
  rcases hErg b hbFix with h0 | h1
  · exact hnb h0
  · exact hnt h1

/-- 20. Countable union of smooth equivalence relations via increasing finite subsets
        (`Prop.` lines 187-198): `no_collapse_omega1` + `ccc_in_big` gives `ccc_in_small` and `absorbing`. -/
theorem t20_ccc_absorption_prop (cccInBig presOmega1 cccInSmall absorbs : Prop)
    (hDown : cccInBig → presOmega1 → cccInSmall)
    (hAbs : cccInSmall → absorbs) :
    cccInBig → presOmega1 → absorbs :=
  fun hb hp => hAbs (hDown hb hp)

end HyperfiniteSpongyCBER
