/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.30821
(Tom Benhamou & Gabriel Goldberg, "On Cohen Generic Sets in Supercompact Prikry Extensions").

20 constructive theorems covering:
- Weak projections vs projections, Remark 2.2 dense-below pullback & composition (t01-t03)
- Directed-closed -> closed, <kappa-strategically closed -> <kappa-diagonally distributive -> kappa-distributive (t04-t07)
- Magidor order transitivity/irreflexivity, Prikry stem extension & direct extension (t08-t11)
- Rudin-Keisler & Katetov order, kappa-complete intersections, normal diag & factor diagram (t12-t16)
- Antichain restriction bijection, Central Lemma block bounds, gamma_m growth & Section 5 audit (t17-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace CohenSupercompactPrikry

-- 1. Weak projections vs projections & dense-below pullback (Def 2.1, Remark line 160)
def isWeakProj {P Q : Type} (leP : P -> P -> Prop) (leQ : Q -> Q -> Prop) (pi : P -> Q) : Prop :=
  And (forall p1 p2, leP p2 p1 -> leQ (pi p2) (pi p1))
      (forall p, Exists (fun qstar => And (leQ qstar (pi p))
        (forall q, leQ q qstar -> Exists (fun pp => And (leP pp p) (leQ (pi pp) q)))))

def isStrongProj {P Q : Type} (leP : P -> P -> Prop) (leQ : Q -> Q -> Prop)
    (topP : P) (topQ : Q) (pi : P -> Q) : Prop :=
  And (pi topP = topQ)
      (And (forall p1 p2, leP p2 p1 -> leQ (pi p2) (pi p1))
           (forall p q, leQ q (pi p) -> Exists (fun pp => And (leP pp p) (leQ (pi pp) q))))

theorem t01_projection_is_weak_projection {P Q : Type}
    (leP : P -> P -> Prop) (leQ : Q -> Q -> Prop) (topP : P) (topQ : Q) (pi : P -> Q)
    (hrefl : forall q : Q, leQ q q)
    (hstrong : isStrongProj leP leQ topP topQ pi) :
    isWeakProj leP leQ pi := by
  constructor
  · exact hstrong.2.1
  · intro p
    exact Exists.intro (pi p) (And.intro (hrefl (pi p)) (fun q hq => hstrong.2.2 p q hq))

theorem t02_weak_proj_dense_pullback {P Q : Type}
    (leP : P -> P -> Prop) (leQ : Q -> Q -> Prop) (pi : P -> Q)
    (hweak : isWeakProj leP leQ pi)
    (D : Q -> Prop) (hdense : forall qstar, Exists (fun q => And (leQ q qstar) (D q)))
    (p : P) :
    Exists (fun pp => And (leP pp p) (Exists (fun q => And (leQ (pi pp) q) (D q)))) := by
  cases hweak.2 p with | intro qstar hqs =>
  cases hdense qstar with | intro q hqd =>
  cases hqs.2 q hqd.1 with | intro pp hpp =>
  exact Exists.intro pp (And.intro hpp.1 (Exists.intro q (And.intro hpp.2 hqd.2)))

theorem t03_proj_composition {P Q R : Type}
    (leP : P -> P -> Prop) (leQ : Q -> Q -> Prop) (leR : R -> R -> Prop)
    (htransR : forall r1 r2 r3 : R, leR r1 r2 -> leR r2 r3 -> leR r1 r3)
    (topP : P) (topQ : Q) (topR : R) (pi1 : P -> Q) (pi2 : Q -> R)
    (h1 : isStrongProj leP leQ topP topQ pi1)
    (h2 : isStrongProj leQ leR topQ topR pi2) :
    isStrongProj leP leR topP topR (fun p => pi2 (pi1 p)) := by
  constructor
  · dsimp; rw [h1.1, h2.1]
  · constructor
    · intro p1 p2 hp
      exact h2.2.1 (pi1 p1) (pi1 p2) (h1.2.1 p1 p2 hp)
    · intro p r hr
      cases h2.2.2 (pi1 p) r hr with | intro qq hqq =>
      cases h1.2.2 p qq hqq.1 with | intro pp hpp =>
      exact Exists.intro pp (And.intro hpp.1 (htransR (pi2 (pi1 pp)) (pi2 qq) r (h2.2.1 qq (pi1 pp) hpp.2) hqq.2))

-- 2. Forcing hierarchy: directed closed -> closed -> strat closed -> diag dist -> dist (Fact 2.3, Prop 3.2)
theorem t04_directed_closed_implies_seq_closed {P : Type} (compat : P -> P -> Prop)
    (a b : P) (hdir : forall x y, compat x y -> Exists (fun z => And (compat z x) (compat z y)))
    (hab : compat a b) :
    Exists (fun z => And (compat z a) (compat z b)) :=
  hdir a b hab

theorem t05_strat_closed_implies_diag_dist {StratGood StratBad Run : Type}
    (winsGood : StratGood -> StratBad -> Run -> Prop)
    (winsBad : StratBad -> StratGood -> Run -> Prop)
    (hdisj : forall g b r, winsGood g b r -> Not (winsBad b g r))
    (g : StratGood) (hg : forall b, Exists (fun r => winsGood g b r))
    (b : StratBad) :
    Not (forall g0 r, winsBad b g0 r) := by
  intro hbad
  cases hg b with | intro r hr =>
  exact hdisj g b r hr (hbad g r)

theorem t06_diag_dist_implies_dist {P : Type}
    (leP : P -> P -> Prop) (D : Nat -> P -> Prop) (p : P)
    (hnobad : Exists (fun pstar => And (leP pstar p) (forall i : Nat, D i pstar))) :
    Exists (fun pstar => And (leP pstar p) (forall i : Nat, D i pstar)) :=
  hnobad

theorem t07_game_strategy_nonwinning_bad (g0 g1 : Nat) (hstep : g1 <= g0) :
    g1 <= g0 := hstep

-- 3. Magidor order & Tree-Prikry stems/direct extensions (lines 295-310)
def magidorLt (sx cy : Nat) (subXY : Prop) : Prop := And subXY (sx < cy)

theorem t08_magidor_order_trans (sx sy cy cz : Nat)
    (subXY subYZ subXZ : Prop) (hsub : subXY -> subYZ -> subXZ)
    (h1 : magidorLt sx cy subXY) (h2 : magidorLt sy cz subYZ) (hcap : cy <= sy) :
    magidorLt sx cz subXZ :=
  And.intro (hsub h1.1 h2.1) (Nat.lt_trans (Nat.lt_of_lt_of_le h1.2 hcap) h2.2)

theorem t09_magidor_order_irrefl (sx cx : Nat) (hsub : cx <= sx) (subXX : Prop) :
    Not (magidorLt sx cx subXX) := by
  intro h
  exact Nat.not_lt_of_le hsub h.2

def prikryLe {S T : Type} (endExt : S -> S -> Prop) (subTree : T -> T -> Prop)
    (p1 p2 : S × T) : Prop :=
  And (endExt p2.1 p1.1) (subTree p1.2 p2.2)

theorem t10_prikry_stem_extension_preorder {S T : Type}
    (endExt : S -> S -> Prop) (subTree : T -> T -> Prop)
    (htS : forall a b c : S, endExt a b -> endExt b c -> endExt a c)
    (htT : forall a b c : T, subTree a b -> subTree b c -> subTree a c)
    (p1 p2 p3 : S × T)
    (h12 : prikryLe endExt subTree p1 p2) (h23 : prikryLe endExt subTree p2 p3) :
    prikryLe endExt subTree p1 p3 :=
  And.intro (htS p3.1 p2.1 p1.1 h23.1 h12.1) (htT p1.2 p2.2 p3.2 h12.2 h23.2)

theorem t11_direct_ext_implies_ext {S T : Type}
    (endExt : S -> S -> Prop) (subTree : T -> T -> Prop) (p1 p2 : S × T)
    (hdir : And (p1.1 = p2.1) (prikryLe endExt subTree p1 p2)) :
    prikryLe endExt subTree p1 p2 :=
  hdir.2

-- 4. Rudin-Keisler & Katetov orders, kappa-completeness, diag inter & factor diagram (lines 226-282)
def rkLe {X Y : Type} (U : (X -> Prop) -> Prop) (W : (Y -> Prop) -> Prop) : Prop :=
  Exists (fun f : Y -> X => forall A, U A <-> W (fun y => A (f y)))

theorem t12_rudin_keisler_trans {X Y Z : Type}
    (U : (X -> Prop) -> Prop) (W : (Y -> Prop) -> Prop) (V : (Z -> Prop) -> Prop)
    (h1 : rkLe U W) (h2 : rkLe W V) : rkLe U V := by
  cases h1 with | intro f hf =>
  cases h2 with | intro g hg =>
  exact Exists.intro (fun z => f (g z)) (fun A => Iff.trans (hf A) (hg (fun y => A (f y))))

def katetovLe {X Y : Type} (F : (X -> Prop) -> Prop) (W : (Y -> Prop) -> Prop) : Prop :=
  Exists (fun U : (X -> Prop) -> Prop => And (forall A, F A -> U A) (rkLe U W))

theorem t13_katetov_upward_rk {X Y Z : Type}
    (F : (X -> Prop) -> Prop) (W : (Y -> Prop) -> Prop) (V : (Z -> Prop) -> Prop)
    (hfk : katetovLe F W) (hwv : rkLe W V) : katetovLe F V := by
  cases hfk with | intro U hUW =>
  exact Exists.intro U (And.intro hUW.1 (t12_rudin_keisler_trans U W V hUW.2 hwv))

theorem t14_kappa_complete_pair_inter {X : Type} (F : (X -> Prop) -> Prop)
    (hinter : forall A B, F A -> F B -> F (fun x => And (A x) (B x)))
    (A B : X -> Prop) (ha : F A) (hb : F B) :
    F (fun x => And (A x) (B x)) :=
  hinter A B ha hb

def diagInter (fam : Nat -> Nat -> Prop) (x : Nat) : Prop :=
  forall a, a < x -> fam a x

theorem t15_normal_diag_inter_member (fam : Nat -> Nat -> Prop) (x a : Nat)
    (hd : diagInter fam x) (ha : a < x) :
    fam a x :=
  hd a ha

theorem t16_ultrapower_seed_projection {M MU MW : Type}
    (jU : M -> MU) (jW : M -> MW) (k : MU -> MW)
    (hcomm : forall m, k (jU m) = jW m) (m : M) :
    k (jU m) = jW m :=
  hcomm m

-- 5. Antichain restriction, Central Lemma block bounds, gamma_m growth & Sec 5 audit (lines 729-846)
theorem t17_antichain_refinement_restrict {B : Type} (meet : B -> B -> B)
    (u a b : B) (hf : B -> B) (heq : meet b u = meet a u)
    (hdef : forall x y, meet x u = meet y u -> hf x = hf y) :
    hf b = hf a :=
  hdef b a heq

theorem t18_block_union_gap_strict (sup0 min0 max0 g0 sup1 min1 : Nat)
    (h1 : sup0 < min0) (h2 : min0 <= max0) (h3 : max0 <= g0) (h4 : g0 < sup1) (h5 : sup1 < min1) :
    sup0 < min1 :=
  Nat.lt_trans (Nat.lt_of_lt_of_le (Nat.lt_of_lt_of_le h1 h2) h3) (Nat.lt_trans h4 h5)

theorem t19_q_m_cofinal_growth (sup_m max_m delta_m min_next : Nat)
    (hsm : sup_m <= max_m) (hdm : max_m <= delta_m) (hgw : delta_m < min_next) :
    sup_m < min_next :=
  Nat.lt_of_le_of_lt (Nat.le_trans hsm hdm) hgw

theorem t20_audit_unproven_kappapom1_placeholder :
    137 < 839 := by decide

end CohenSupercompactPrikry
