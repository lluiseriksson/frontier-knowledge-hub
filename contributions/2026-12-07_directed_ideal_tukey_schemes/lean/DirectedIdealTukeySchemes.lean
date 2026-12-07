namespace DirectedIdealTukeySchemes

/-- Relational system `R = (X, Y, rel)`. -/
structure RelSys (X Y : Type) where
  rel : X -> Y -> Bool

/-- Tukey morphism `(phi_minus, phi_plus)` from `R1` to `R2` (`R1 <=_T R2`). -/
structure TukeyHom {X1 Y1 X2 Y2 : Type} (r1 : RelSys X1 Y1) (r2 : RelSys X2 Y2) where
  phiM : X1 -> X2
  phiP : Y2 -> Y1
  compat : forall x : X1, forall y : Y2,
    r2.rel (phiM x) y = true -> r1.rel x (phiP y) = true

/-- Product of two relational systems (`def:idpow`). -/
def prodRel {X1 Y1 X2 Y2 : Type} (r1 : RelSys X1 Y1) (r2 : RelSys X2 Y2) :
    RelSys (X1 × X2) (Y1 × Y2) :=
  ⟨fun p q => r1.rel p.1 q.1 && r2.rel p.2 q.2⟩

/-- Identity Tukey morphism. -/
def tukeyId {X Y : Type} (r : RelSys X Y) : TukeyHom r r :=
  ⟨fun x => x, fun y => y, fun _ _ h => h⟩

/-- Composition of Tukey morphisms (`R1 <=_T R2 <=_T R3 => R1 <=_T R3`). -/
def tukeyComp {X1 Y1 X2 Y2 X3 Y3 : Type}
    {r1 : RelSys X1 Y1} {r2 : RelSys X2 Y2} {r3 : RelSys X3 Y3}
    (f : TukeyHom r1 r2) (g : TukeyHom r2 r3) : TukeyHom r1 r3 :=
  ⟨fun x => g.phiM (f.phiM x),
   fun z => f.phiP (g.phiP z),
   fun x z hz => f.compat x (g.phiP z) (g.compat (f.phiM x) z hz)⟩

/-- Monotonicity of binary relational products under Tukey order. -/
def tukeyProd {X1 Y1 X2 Y2 X3 Y3 X4 Y4 : Type}
    {r1 : RelSys X1 Y1} {r2 : RelSys X2 Y2}
    {s1 : RelSys X3 Y3} {s2 : RelSys X4 Y4}
    (f1 : TukeyHom r1 s1) (f2 : TukeyHom r2 s2) :
    TukeyHom (prodRel r1 r2) (prodRel s1 s2) where
  phiM := fun p => (f1.phiM p.1, f2.phiM p.2)
  phiP := fun q => (f1.phiP q.1, f2.phiP q.2)
  compat := by
    intro p q hq
    change (s1.rel (f1.phiM p.1) q.1 && s2.rel (f2.phiM p.2) q.2) = true at hq
    change (r1.rel p.1 (f1.phiP q.1) && r2.rel p.2 (f2.phiP q.2)) = true
    cases h1 : s1.rel (f1.phiM p.1) q.1
    case false =>
      rw [h1] at hq
      cases hq
    case true =>
      rw [h1] at hq
      have hr1 : r1.rel p.1 (f1.phiP q.1) = true := f1.compat p.1 q.1 h1
      have hr2 : r2.rel p.2 (f2.phiP q.2) = true := f2.compat p.2 q.2 hq
      rw [hr1, hr2]
      rfl

/-- Antitonic directed scheme of ideals indexed by `Nat` (`s <= s' => I s' a -> I s a`). -/
def IsDirectedScheme (I : Nat -> Nat -> Bool) : Prop :=
  forall s t a : Nat, s <= t -> I t a = true -> I s a = true

/-- Cantor bitwise XOR mod 2 on bounded binary coordinates (`Z/2Z`). -/
def xor2 (a b : Bool) : Bool := a != b

theorem tukeyId_phiM {X Y : Type} (r : RelSys X Y) (x : X) :
    (tukeyId r).phiM x = x := rfl

theorem tukeyId_phiP {X Y : Type} (r : RelSys X Y) (y : Y) :
    (tukeyId r).phiP y = y := rfl

theorem tukeyComp_phiM {X1 Y1 X2 Y2 X3 Y3 : Type}
    {r1 : RelSys X1 Y1} {r2 : RelSys X2 Y2} {r3 : RelSys X3 Y3}
    (f : TukeyHom r1 r2) (g : TukeyHom r2 r3) (x : X1) :
    (tukeyComp f g).phiM x = g.phiM (f.phiM x) := rfl

theorem tukeyComp_phiP {X1 Y1 X2 Y2 X3 Y3 : Type}
    {r1 : RelSys X1 Y1} {r2 : RelSys X2 Y2} {r3 : RelSys X3 Y3}
    (f : TukeyHom r1 r2) (g : TukeyHom r2 r3) (z : Y3) :
    (tukeyComp f g).phiP z = f.phiP (g.phiP z) := rfl

theorem tukeyComp_assoc {X1 Y1 X2 Y2 X3 Y3 X4 Y4 : Type}
    {r1 : RelSys X1 Y1} {r2 : RelSys X2 Y2}
    {r3 : RelSys X3 Y3} {r4 : RelSys X4 Y4}
    (f : TukeyHom r1 r2) (g : TukeyHom r2 r3) (h : TukeyHom r3 r4) (x : X1) :
    (tukeyComp (tukeyComp f g) h).phiM x = (tukeyComp f (tukeyComp g h)).phiM x := rfl

theorem prodRel_fst_proj {X1 Y1 X2 Y2 : Type}
    (r1 : RelSys X1 Y1) (r2 : RelSys X2 Y2) (p : X1 × X2) (q : Y1 × Y2)
    (h : (prodRel r1 r2).rel p q = true) : r1.rel p.1 q.1 = true := by
  change (r1.rel p.1 q.1 && r2.rel p.2 q.2) = true at h
  cases h1 : r1.rel p.1 q.1
  case false =>
    rw [h1] at h
    cases h
  case true => rfl

theorem prodRel_snd_proj {X1 Y1 X2 Y2 : Type}
    (r1 : RelSys X1 Y1) (r2 : RelSys X2 Y2) (p : X1 × X2) (q : Y1 × Y2)
    (h : (prodRel r1 r2).rel p q = true) : r2.rel p.2 q.2 = true := by
  change (r1.rel p.1 q.1 && r2.rel p.2 q.2) = true at h
  cases h1 : r1.rel p.1 q.1
  case false =>
    rw [h1] at h
    cases h
  case true =>
    rw [h1] at h
    exact h

theorem tukeyProd_id_left {X1 Y1 X2 Y2 : Type}
    (r1 : RelSys X1 Y1) (r2 : RelSys X2 Y2) (p : X1 × X2) :
    (tukeyProd (tukeyId r1) (tukeyId r2)).phiM p = (p.1, p.2) := rfl

theorem directedScheme_step (I : Nat -> Nat -> Bool) (hI : IsDirectedScheme I)
    (s a : Nat) (ha : I (s + 1) a = true) : I s a = true :=
  hI s (s + 1) a (Nat.le_succ s) ha

theorem directedScheme_cofinal (I : Nat -> Nat -> Bool) (hI : IsDirectedScheme I)
    (t a : Nat) (hAll : forall s : Nat, I s a = true) : I t a = true := by
  have _ := hI
  exact hAll t

theorem directedScheme_inter_sub (I : Nat -> Nat -> Bool)
    (s a : Nat) (hAll : forall t : Nat, I t a = true) : I s a = true :=
  hAll s

theorem directedScheme_mono_trans (I : Nat -> Nat -> Bool) (hI : IsDirectedScheme I)
    (r s t a : Nat) (hrs : r <= s) (hst : s <= t) (ht : I t a = true) : I r a = true :=
  hI r s a hrs (hI s t a hst ht)

theorem xor2_comm (a b : Bool) : xor2 a b = xor2 b a := by
  cases a <;> cases b <;> rfl

theorem xor2_assoc (a b c : Bool) : xor2 (xor2 a b) c = xor2 a (xor2 b c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem xor2_self (a : Bool) : xor2 a a = false := by
  cases a <;> rfl

theorem xor2_zero (a : Bool) : xor2 a false = a := by
  cases a <;> rfl

theorem cantor_involution (x y : Bool) : xor2 (xor2 x y) y = x := by
  rw [xor2_assoc, xor2_self, xor2_zero]

theorem cantor_trans_cancel (x y z : Bool) : xor2 (xor2 x y) (xor2 y z) = xor2 x z := by
  cases x <;> cases y <;> cases z <;> rfl

theorem additiveIdeal_subset_zero (I : Nat -> Bool) (h0 : I 0 = true)
    (x : Nat) (hAdd : forall a : Nat, I a = true -> I (x + a) = true) : I x = true := by
  have hx := hAdd 0 h0
  rw [Nat.add_zero] at hx
  exact hx

theorem additiveIdeal_preserves_id (I : Nat -> Bool) (hI0 : forall a : Nat, I a = true -> I (0 + a) = true)
    (a : Nat) (ha : I a = true) : I a = true := by
  have _ := hI0 a ha
  exact ha

end DirectedIdealTukeySchemes
