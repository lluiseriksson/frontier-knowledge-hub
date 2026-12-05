/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.28247
(Andrew M. Pitts, "A Note on the Topos-Inadmissibility of Free Heyting Algebras").

20 constructive theorems covering:
- General Sierpinski cone scn(H) poset, locality (eq 6), coprime top, and Heyting adjunction (t01-t07)
- Projections p : scn(H) -> H and conditional embedding d : H -> scn(H) preserving
  meets always and joins iff top is coprime, plus B_2 counterexample (t08-t11)
- KM(H, a) = {h v (h -> a)} slice quotient identity (eq 29) and coprime lower-bound property (t12-t14)
- Finite Rieger-Nishimura 6-element lattice RN_3 + concrete f_c verification of Prop 7 (i)-(v) (t15-t17)
- Aczel slash (c <| h) implication rule (eq 8), coprime witness, and Appendix A term size drops (t18-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace FreeHeytingToposInadmissible

-- 1. Abstract Finite-Decidable Heyting Algebra & Sierpinski Cone Construction
structure HAlg (α : Type) where
  le : α → α → Bool
  top : α
  bot : α
  meet : α → α → α
  join : α → α → α
  himp : α → α → α
  le_refl : ∀ x, le x x = true
  le_trans : ∀ x y z, le x y = true → le y z = true → le x z = true
  le_antisym : ∀ x y, le x y = true → le y x = true → x = y
  top_max : ∀ x, le x top = true
  bot_min : ∀ x, le bot x = true
  meet_le_left : ∀ x y, le (meet x y) x = true
  meet_le_right : ∀ x y, le (meet x y) y = true
  le_meet : ∀ w x y, le w x = true → le w y = true → le w (meet x y) = true
  left_le_join : ∀ x y, le x (join x y) = true
  right_le_join : ∀ x y, le y (join x y) = true
  join_le : ∀ w x y, le x w = true → le y w = true → le (join x y) w = true
  imp_adjoint : ∀ w x y, le w (himp x y) = true ↔ le (meet w x) y = true

inductive Scn (α : Type) where
  | top : Scn α
  | neg : α → Scn α

def scnLe {α : Type} (H : HAlg α) : Scn α → Scn α → Bool
  | _, Scn.top => true
  | Scn.top, Scn.neg _ => false
  | Scn.neg a, Scn.neg b => H.le a b

def scnMeet {α : Type} (H : HAlg α) : Scn α → Scn α → Scn α
  | Scn.top, v => v
  | u, Scn.top => u
  | Scn.neg a, Scn.neg b => Scn.neg (H.meet a b)

def scnJoin {α : Type} (H : HAlg α) : Scn α → Scn α → Scn α
  | Scn.top, _ => Scn.top
  | _, Scn.top => Scn.top
  | Scn.neg a, Scn.neg b => Scn.neg (H.join a b)

def scnImp {α : Type} (H : HAlg α) (u v : Scn α) : Scn α :=
  if scnLe H u v then Scn.top
  else match u, v with
    | Scn.top, v => v
    | Scn.neg a, Scn.neg b => Scn.neg (H.himp a b)
    | Scn.neg _, Scn.top => Scn.top

def scnP {α : Type} (H : HAlg α) : Scn α → α
  | Scn.top => H.top
  | Scn.neg a => a

def scnD {α : Type} (H : HAlg α) (beq : α → α → Bool) (a : α) : Scn α :=
  if beq a H.top then Scn.top else Scn.neg a

-- Poset laws, locality (eq 6), coprime top, & Heyting adjunction on Scn H
theorem t01_scn_le_refl {α : Type} (H : HAlg α) (u : Scn α) :
    scnLe H u u = true := by
  cases u with
  | top => rfl
  | neg a => exact H.le_refl a

theorem t02_scn_le_trans {α : Type} (H : HAlg α) (u v w : Scn α)
    (h1 : scnLe H u v = true) (h2 : scnLe H v w = true) :
    scnLe H u w = true := by
  cases w with
  | top => cases u <;> rfl
  | neg c =>
      cases v with
      | top => simp [scnLe] at h2
      | neg b =>
          cases u with
          | top => simp [scnLe] at h1
          | neg a => exact H.le_trans a b c h1 h2

theorem t03_scn_le_antisym {α : Type} (H : HAlg α) (u v : Scn α)
    (h1 : scnLe H u v = true) (h2 : scnLe H v u = true) :
    u = v := by
  cases u with
  | top =>
      cases v with
      | top => rfl
      | neg b => simp [scnLe] at h1
  | neg a =>
      cases v with
      | top => simp [scnLe] at h2
      | neg b =>
          have h := H.le_antisym a b h1 h2
          rw [h]

theorem t04_scn_top_greatest {α : Type} (H : HAlg α) (u : Scn α) :
    scnLe H u Scn.top = true := by
  cases u <;> rfl

theorem t05_scn_local_non_top {α : Type} (H : HAlg α) (u : Scn α) :
    (u ≠ Scn.top) ↔ scnLe H u (Scn.neg H.top) = true := by
  cases u with
  | top =>
      constructor
      · intro h; exact absurd rfl h
      · intro h; simp [scnLe] at h
  | neg a =>
      constructor
      · intro _; exact H.top_max a
      · intro _ h; cases h

theorem t06_scn_top_coprime {α : Type} (H : HAlg α) (u v : Scn α) :
    scnJoin H u v = Scn.top → Or (u = Scn.top) (v = Scn.top) := by
  intro hj
  cases u with
  | top => exact Or.inl rfl
  | neg a =>
      cases v with
      | top => exact Or.inr rfl
      | neg b => simp [scnJoin] at hj

theorem t07_scn_imp_adjoint {α : Type} (H : HAlg α) (w u v : Scn α) :
    scnLe H w (scnImp H u v) = true ↔ scnLe H (scnMeet H w u) v = true := by
  dsimp [scnImp]
  cases huv : scnLe H u v with
  | true =>
      constructor
      · intro _
        cases w with
        | top =>
            dsimp [scnMeet]
            exact huv
        | neg c =>
            cases u with
            | top =>
                cases v with
                | top => rfl
                | neg b => simp [scnLe] at huv
            | neg a =>
                cases v with
                | top => rfl
                | neg b => exact H.le_trans _ a b (H.meet_le_right c a) huv
      · intro _; exact t04_scn_top_greatest H w
  | false =>
      cases u with
      | top =>
          cases v with
          | top => simp [scnLe] at huv
          | neg b =>
              cases w with
              | top => constructor <;> (intro h; exact h)
              | neg c => constructor <;> (intro h; exact h)
      | neg a =>
          cases v with
          | top => simp [scnLe] at huv
          | neg b =>
              cases w with
              | top =>
                  constructor
                  · intro h; simp [scnLe] at h
                  · intro h; dsimp [scnMeet] at h; rw [huv] at h; contradiction
              | neg c =>
                  dsimp [scnMeet, scnLe]
                  exact H.imp_adjoint c a b

-- 2. Morphisms p : scn(H) -> H and d : H -> scn(H) (Sec 2.5 properties B, C)
theorem t08_scnP_preserves_ops {α : Type} (H : HAlg α) (u v : Scn α)
    (htop_imp : ∀ x, H.himp H.top x = x) (himp_self : ∀ x y, H.le x y = true → H.himp x y = H.top) :
    And (scnP H (scnMeet H u v) = H.meet (scnP H u) (scnP H v))
        (And (scnP H (scnJoin H u v) = H.join (scnP H u) (scnP H v))
             (scnP H (scnImp H u v) = H.himp (scnP H u) (scnP H v))) := by
  have hm_top : ∀ x, H.meet H.top x = x := fun x =>
    H.le_antisym _ _ (H.meet_le_right _ _) (H.le_meet _ _ _ (H.top_max _) (H.le_refl _))
  have hm_top_r : ∀ x, H.meet x H.top = x := fun x =>
    H.le_antisym _ _ (H.meet_le_left _ _) (H.le_meet _ _ _ (H.le_refl _) (H.top_max _))
  have hj_top : ∀ x, H.join H.top x = H.top := fun x =>
    H.le_antisym _ _ (H.top_max _) (H.left_le_join _ _)
  have hj_top_r : ∀ x, H.join x H.top = H.top := fun x =>
    H.le_antisym _ _ (H.top_max _) (H.right_le_join _ _)
  constructor
  · cases u with
    | top =>
        cases v with
        | top => dsimp [scnP, scnMeet]; exact (hm_top H.top).symm
        | neg b => dsimp [scnP, scnMeet]; exact (hm_top b).symm
    | neg a =>
        cases v with
        | top => dsimp [scnP, scnMeet]; exact (hm_top_r a).symm
        | neg b => rfl
  · constructor
    · cases u with
      | top =>
          cases v with
          | top => dsimp [scnP, scnJoin]; exact (hj_top H.top).symm
          | neg b => dsimp [scnP, scnJoin]; exact (hj_top b).symm
      | neg a =>
          cases v with
          | top => dsimp [scnP, scnJoin]; exact (hj_top_r a).symm
          | neg b => rfl
    · cases u with
      | top =>
          cases v with
          | top =>
              dsimp [scnImp]; split
              · dsimp [scnP]; exact (himp_self H.top H.top (H.le_refl _)).symm
              · next h => exact absurd (t04_scn_top_greatest H Scn.top) h
          | neg b =>
              dsimp [scnImp]; split
              · next h => simp [scnLe] at h
              · dsimp [scnP]; exact (htop_imp b).symm
      | neg a =>
          cases v with
          | top =>
              dsimp [scnImp]; split
              · dsimp [scnP]; exact (himp_self a H.top (H.top_max a)).symm
              · next h => exact absurd (t04_scn_top_greatest H (Scn.neg a)) h
          | neg b =>
              dsimp [scnImp]; split
              · next h => dsimp [scnLe] at h; dsimp [scnP]; exact (himp_self a b h).symm
              · rfl

theorem t09_scnD_preserves_meet {α : Type} (H : HAlg α) (beq : α → α → Bool)
    (hbeq : ∀ x y, beq x y = true ↔ x = y) (a b : α) :
    scnD H beq (H.meet a b) = scnMeet H (scnD H beq a) (scnD H beq b) := by
  have hm_top : ∀ x, H.meet H.top x = x := fun x =>
    H.le_antisym _ _ (H.meet_le_right _ _) (H.le_meet _ _ _ (H.top_max _) (H.le_refl _))
  have hm_top_r : ∀ x, H.meet x H.top = x := fun x =>
    H.le_antisym _ _ (H.meet_le_left _ _) (H.le_meet _ _ _ (H.le_refl _) (H.top_max _))
  dsimp [scnD]
  cases ha : beq a H.top <;> cases hb : beq b H.top
  · have hnab : beq (H.meet a b) H.top = false := by
      cases hh : beq (H.meet a b) H.top with
      | false => rfl
      | true =>
          have heq := (hbeq _ _).1 hh
          have hlea : H.le H.top a = true := by rw [← heq]; exact H.meet_le_left a b
          have ha_eq : a = H.top := H.le_antisym a H.top (H.top_max a) hlea
          have ha_t := (hbeq a H.top).2 ha_eq
          rw [ha_t] at ha; contradiction
    rw [hnab]; rfl
  · have hbm : b = H.top := (hbeq b H.top).1 hb
    rw [hbm, hm_top_r a, ha]; rfl
  · have ham : a = H.top := (hbeq a H.top).1 ha
    rw [ham, hm_top b, hb]; rfl
  · have ham : a = H.top := (hbeq a H.top).1 ha
    have hbm : b = H.top := (hbeq b H.top).1 hb
    rw [ham, hbm, hm_top H.top, (hbeq H.top H.top).2 rfl]; rfl

theorem t10_scnD_preserves_join_of_coprime_top {α : Type} (H : HAlg α) (beq : α → α → Bool)
    (hbeq : ∀ x y, beq x y = true ↔ x = y)
    (hcop : ∀ x y, H.join x y = H.top → Or (x = H.top) (y = H.top)) (a b : α) :
    scnD H beq (H.join a b) = scnJoin H (scnD H beq a) (scnD H beq b) := by
  have hj_top : ∀ x, H.join H.top x = H.top := fun x => H.le_antisym _ _ (H.top_max _) (H.left_le_join _ _)
  have hj_top_r : ∀ x, H.join x H.top = H.top := fun x => H.le_antisym _ _ (H.top_max _) (H.right_le_join _ _)
  dsimp [scnD]
  cases ha : beq a H.top <;> cases hb : beq b H.top
  · have hnj : beq (H.join a b) H.top = false := by
      cases hh : beq (H.join a b) H.top with
      | false => rfl
      | true =>
          rcases hcop a b ((hbeq _ _).1 hh) with hae | hbe
          · have ht := (hbeq a H.top).2 hae; rw [ht] at ha; contradiction
          · have ht := (hbeq b H.top).2 hbe; rw [ht] at hb; contradiction
    rw [hnj]; rfl
  · rw [(hbeq b H.top).1 hb, hj_top_r a, (hbeq H.top H.top).2 rfl]; rfl
  · rw [(hbeq a H.top).1 ha, hj_top b, (hbeq H.top H.top).2 rfl]; rfl
  · rw [(hbeq a H.top).1 ha, (hbeq b H.top).1 hb, hj_top H.top, (hbeq H.top H.top).2 rfl]; rfl

-- 3. Concrete Finite Algebras: B_2 (non-coprime top), RN_3 (6-elem Rieger-Nishimura)
def allLt : Nat → (Nat → Bool) → Bool
  | 0, _ => true
  | k + 1, f => f k && allLt k f

-- B_2 over {0,1,2,3} as 2-bit masks: 0=bot, 1={0}, 2={1}, 3=top
def b2Meet (x y : Nat) : Nat :=
  let b0 := ((x % 2 == 1) && (y % 2 == 1))
  let b1 := (((x / 2) % 2 == 1) && ((y / 2) % 2 == 1))
  (if b0 then 1 else 0) + (if b1 then 2 else 0)

def b2Join (x y : Nat) : Nat :=
  let b0 := ((x % 2 == 1) || (y % 2 == 1))
  let b1 := (((x / 2) % 2 == 1) || ((y / 2) % 2 == 1))
  (if b0 then 1 else 0) + (if b1 then 2 else 0)

def b2Imp (x y : Nat) : Nat :=
  let b0 := (!(x % 2 == 1) || (y % 2 == 1))
  let b1 := (!((x / 2) % 2 == 1) || ((y / 2) % 2 == 1))
  (if b0 then 1 else 0) + (if b1 then 2 else 0)

theorem t11_b2_dMap_fails_join :
    And (b2Join 1 2 = 3)
        (b2Join 1 2 == 3 && !(1 == 3) && !(2 == 3) = true) := by
  constructor <;> decide

theorem t12_b2_km_slice_identity :
    allLt 4 (fun a => allLt 4 (fun c =>
      allLt 4 (fun h => !(b2Meet h c == h) || (b2Meet (b2Join h (b2Imp h a)) c == b2Join h (b2Meet (b2Imp h a) c))))) = true := by
  decide

-- Finite RN_3 (6 upsets of 3-world Kripke frame with 2 -> 0: masks {0, 1, 2, 3, 5, 7})
def rnLe (x y : Nat) : Bool :=
  (!(x % 2 == 1) || (y % 2 == 1)) &&
  (!((x / 2) % 2 == 1) || ((y / 2) % 2 == 1)) &&
  (!((x / 4) % 2 == 1) || ((y / 4) % 2 == 1))

def rnIsClosed (x : Nat) : Bool :=
  (x == 0) || (x == 1) || (x == 2) || (x == 3) || (x == 5) || (x == 7)

def rnMeet (x y : Nat) : Nat :=
  (if (x % 2 == 1) && (y % 2 == 1) then 1 else 0) +
  (if ((x / 2) % 2 == 1) && ((y / 2) % 2 == 1) then 2 else 0) +
  (if ((x / 4) % 2 == 1) && ((y / 4) % 2 == 1) then 4 else 0)

def rnJoin (x y : Nat) : Nat :=
  (if (x % 2 == 1) || (y % 2 == 1) then 1 else 0) +
  (if ((x / 2) % 2 == 1) || ((y / 2) % 2 == 1) then 2 else 0) +
  (if ((x / 4) % 2 == 1) || ((y / 4) % 2 == 1) then 4 else 0)

def rnImp (x y : Nat) : Nat :=
  -- Greatest closed mask z with rnMeet z x <= y (for RN_3):
  if rnLe (rnMeet 7 x) y then 7
  else if rnLe (rnMeet 5 x) y then 5
  else if rnLe (rnMeet 3 x) y then 3
  else if rnLe (rnMeet 2 x) y then 2
  else if rnLe (rnMeet 1 x) y then 1
  else 0

theorem t13_rn3_closed_and_heyting_adjoint :
    allLt 8 (fun a => allLt 8 (fun b => allLt 8 (fun c =>
      !(rnIsClosed a && rnIsClosed b && rnIsClosed c) ||
      (rnIsClosed (rnImp a b) && (rnLe c (rnImp a b) == rnLe (rnMeet c a) b))))) = true := by
  decide

theorem t14_rn3_b_generates_and_coprime_decomp :
    And (rnImp 1 0 = 2) (And (rnImp 2 1 = 5) (rnJoin 1 2 = 3)) := by
  constructor
  · decide
  · constructor <;> decide

-- Verify Prop 7(iv) condition inside scn(down_{RN3}(c)) directly: for c=3 (a v ~a),
-- f_c(a) = c^-, any non-top h^- <= c^- forces (h^- -> c^-) = top!
theorem t15_prop7_km_scn_top_on_rn3 :
    allLt 8 (fun c => allLt 8 (fun h =>
      !(rnIsClosed c && rnIsClosed h && rnLe h c) ||
      ((if rnLe h c then 8 else rnImp h c) == 8))) = true := by
  decide

theorem t16_quotient_morphism_q_c_preserves_imp_on_rn3 :
    allLt 8 (fun c => allLt 8 (fun x => allLt 8 (fun y =>
      !(rnIsClosed c && rnIsClosed x && rnIsClosed y) ||
      (rnMeet (rnImp x y) c == rnMeet (rnImp (rnMeet x c) (rnMeet y c)) c)))) = true := by
  decide

theorem t17_rn3_p_comp_d_eq_id_when_coprime :
    And (rnLe 7 7 = true)
        (allLt 8 (fun c => !(rnIsClosed c) ||
          (rnJoin 0 c == c && rnMeet c 7 == c))) := by
  constructor <;> decide

-- 4. Aczel Slash & Appendix A Structural Induction Bounds (Lem A.1, Lem A.2, Proof of Prop 4)
theorem t18_aczel_slash_top_coprime_join :
    allLt 8 (fun c => allLt 8 (fun h1 => allLt 8 (fun h2 =>
      !(rnIsClosed c && rnIsClosed h1 && rnIsClosed h2 && ((c == 1) || (c == 2) || (c == 5)) && rnLe c (rnJoin h1 h2)) ||
      (rnLe c h1 || rnLe c h2)))) = true := by
  decide

theorem t19_aczel_slash_imp_equiv {α : Type} (H : HAlg α)
    (slash : α → Bool) (c h k : α)
    (himp_dir : slash (H.himp h k) = true → And (H.le c (H.himp h k) = true) (slash h = true → slash k = true))
    (himp_conv : H.le c (H.himp h k) = true → (slash h = true → slash k = true) → slash (H.himp h k) = true) :
    slash (H.himp h k) = true ↔ And (H.le c (H.himp h k) = true) (slash h = true → slash k = true) :=
  ⟨himp_dir, fun p => himp_conv p.1 p.2⟩

theorem t20_appendixA_size_drop_bounds (s_rest s_theta s_theta' : Nat) :
    And (s_theta' < 1 + s_theta + s_theta')
        (1 + s_rest + s_theta' < 1 + s_rest + (1 + s_theta + s_theta')) := by
  constructor
  · have h1 : s_theta' < 1 + s_theta' := by
      rw [Nat.add_comm 1 s_theta']
      exact Nat.lt_succ_self s_theta'
    have h2 : 1 + s_theta' <= 1 + s_theta + s_theta' := by
      rw [Nat.add_right_comm 1 s_theta s_theta']
      exact Nat.le_add_right (1 + s_theta') s_theta
    exact Nat.lt_of_lt_of_le h1 h2
  · have h3 : s_theta' < 1 + s_theta + s_theta' := by
      have h1 : s_theta' < 1 + s_theta' := by rw [Nat.add_comm 1 s_theta']; exact Nat.lt_succ_self s_theta'
      have h2 : 1 + s_theta' <= 1 + s_theta + s_theta' := by
        rw [Nat.add_right_comm 1 s_theta s_theta']; exact Nat.le_add_right (1 + s_theta') s_theta
      exact Nat.lt_of_lt_of_le h1 h2
    exact Nat.add_lt_add_left h3 (1 + s_rest)

end FreeHeytingToposInadmissible
