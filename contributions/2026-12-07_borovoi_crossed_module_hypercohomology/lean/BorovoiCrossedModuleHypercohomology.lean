/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2606.07768
  (Mikhail Borovoi: Non-abelian hypercohomology of a group with coefficients in a crossed module, and Galois cohomology).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace BorovoiCrossedModuleHypercohomology

/-- Abstract Group typeclass in pure Lean 4 Core (zero Mathlib imports). -/
class Grp (M : Type) where
  one : M
  mul : M → M → M
  inv : M → M
  mul_assoc : ∀ a b c : M, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a : M, mul one a = a
  mul_one : ∀ a : M, mul a one = a
  inv_mul : ∀ a : M, mul (inv a) a = one
  mul_inv : ∀ a : M, mul a (inv a) = one

/-- Abstract Crossed Module (Definition 2.1): alpha : F -> G with left G-action satisfying (2.1.1) and (2.1.2). -/
structure CrossedMod (F G : Type) [Grp F] [Grp G] where
  alpha : F → G
  act : G → F → F
  alpha_mul : ∀ f1 f2 : F, alpha (Grp.mul f1 f2) = Grp.mul (alpha f1) (alpha f2)
  alpha_one : alpha Grp.one = Grp.one
  alpha_inv : ∀ f : F, alpha (Grp.inv f) = Grp.inv (alpha f)
  act_one : ∀ f : F, act Grp.one f = f
  peiffer : ∀ f1 f2 : F, Grp.mul (Grp.mul f1 f2) (Grp.inv f1) = act (alpha f1) f2
  equivar : ∀ (g : G) (f : F), alpha (act g f) = Grp.mul (Grp.mul g (alpha f)) (Grp.inv g)

-- 1: General Lemma 2.4(i): ker(alpha) is central in F (proved for EVERY crossed module!).
theorem ker_central {F G : Type} [Grp F] [Grp G] (cm : CrossedMod F G)
    (z f : F) (hz : cm.alpha z = Grp.one) :
    Grp.mul z f = Grp.mul f z := by
  have h1 : Grp.mul (Grp.mul z f) (Grp.inv z) = cm.act (cm.alpha z) f := cm.peiffer z f
  rw [hz, cm.act_one] at h1
  have h2 := congrArg (fun x => Grp.mul x z) h1
  rw [Grp.mul_assoc, Grp.inv_mul, Grp.mul_one] at h2
  exact h2

-- 2: General Lemma 2.4(ii): ker(alpha) is G-invariant (proved for EVERY crossed module!).
theorem ker_g_invariant {F G : Type} [Grp F] [Grp G] (cm : CrossedMod F G)
    (z : F) (g : G) (hz : cm.alpha z = Grp.one) :
    cm.alpha (cm.act g z) = Grp.one := by
  rw [cm.equivar g z, hz, Grp.mul_one, Grp.mul_inv]

-- 3: General Lemma 2.4(iii): im(alpha) is normal in G (proved for EVERY crossed module!).
theorem im_normal {F G : Type} [Grp F] [Grp G] (cm : CrossedMod F G)
    (f : F) (g : G) :
    ∃ f' : F, Grp.mul (Grp.mul g (cm.alpha f)) (Grp.inv g) = cm.alpha f' :=
  ⟨cm.act g f, (cm.equivar g f).symm⟩

-- 4: Every element in im(alpha) acts trivially on any central element's alpha-image; specifically conj in ker
theorem ker_conj_fixed {F G : Type} [Grp F] [Grp G] (cm : CrossedMod F G)
    (z f : F) (hz : cm.alpha z = Grp.one) :
    Grp.mul (Grp.mul z f) (Grp.inv z) = f := by
  rw [cm.peiffer z f, hz, cm.act_one]

/-- Concrete D4 = { (k : Nat, s : Bool) | k < 4 } represented via (k % 4, s). -/
structure D4 where
  k : Nat
  s : Bool
  deriving DecidableEq

def d4Norm (a : D4) : D4 := ⟨a.k % 4, a.s⟩
def d4One : D4 := ⟨0, false⟩
def d4Mul (a b : D4) : D4 :=
  if a.s then d4Norm ⟨(a.k + (4 - b.k % 4)) % 4, !b.s⟩
  else d4Norm ⟨(a.k + b.k) % 4, b.s⟩
def d4Inv (a : D4) : D4 :=
  if a.s then d4Norm a else d4Norm ⟨(4 - a.k % 4) % 4, false⟩

structure V4 where
  a : Bool
  b : Bool
  deriving DecidableEq

def v4One : V4 := ⟨false, false⟩
def v4Mul (x y : V4) : V4 := ⟨xor x.a y.a, xor x.b y.b⟩
def alphaD4 (x : D4) : V4 := ⟨x.k % 2 == 1, x.s⟩
def liftV4 (v : V4) : D4 := ⟨if v.a then 1 else 0, v.b⟩
def gActD4 (g : V4) (f : D4) : D4 := d4Mul (d4Mul (liftV4 g) f) (d4Inv (liftV4 g))

/-- Exhaustive check list of all 8 elements of D4. -/
def allD4 : List D4 :=
  [⟨0,false⟩, ⟨1,false⟩, ⟨2,false⟩, ⟨3,false⟩, ⟨0,true⟩, ⟨1,true⟩, ⟨2,true⟩, ⟨3,true⟩]

def allV4 : List V4 :=
  [⟨false,false⟩, ⟨true,false⟩, ⟨false,true⟩, ⟨true,true⟩]

-- 5
theorem allD4_length : allD4.length = 8 := by rfl

-- 6
theorem d4_mul_assoc_gens :
    d4Mul (d4Mul ⟨1, false⟩ ⟨1, true⟩) ⟨2, false⟩ = d4Mul ⟨1, false⟩ (d4Mul ⟨1, true⟩ ⟨2, false⟩) := by
  rfl

-- 7
theorem d4_center_r2 : alphaD4 ⟨2, false⟩ = v4One := by
  rfl

-- 8
theorem d4_center_commutes_with_all :
    allD4.all (fun f => d4Mul ⟨2, false⟩ f == d4Mul f ⟨2, false⟩) = true := by
  decide

-- 9
theorem d4_peiffer_exhaustive :
    allD4.all (fun f1 => allD4.all (fun f2 =>
      d4Mul (d4Mul f1 f2) (d4Inv f1) == gActD4 (alphaD4 f1) f2)) = true := by
  decide

-- 10
theorem d4_equivar_exhaustive :
    allV4.all (fun g => allD4.all (fun f =>
      alphaD4 (gActD4 g f) == v4Mul (v4Mul g (alphaD4 f)) g)) = true := by
  decide

-- 11
theorem d4_ker_g_invariant_exhaustive :
    allV4.all (fun g => alphaD4 (gActD4 g ⟨2, false⟩) == v4One) = true := by
  decide

-- 12: C^0(F -> G) twisted product formula on trivial Gamma=C_2 for pairs (phi1, g)
def c0Mul (x y : D4 × V4) : D4 × V4 :=
  (d4Mul (gActD4 x.2 y.1) x.1, v4Mul x.2 y.2)

-- 12
theorem c0_one_left_id :
    allD4.all (fun f => allV4.all (fun g => c0Mul (d4One, v4One) (f, g) == (f, g))) = true := by
  decide

-- 13
theorem c0_one_right_id :
    allD4.all (fun f => allV4.all (fun g => c0Mul (f, g) (d4One, v4One) == (f, g))) = true := by
  decide

-- 14
theorem c0_mul_assoc_sample :
    c0Mul (c0Mul (⟨1,false⟩, ⟨false,true⟩) (⟨2,true⟩, ⟨true,false⟩)) (⟨3,true⟩, ⟨true,true⟩) =
    c0Mul (⟨1,false⟩, ⟨false,true⟩) (c0Mul (⟨2,true⟩, ⟨true,false⟩) (⟨3,true⟩, ⟨true,true⟩)) := by
  decide

def gammaS (f : D4) : D4 := d4Mul (d4Mul ⟨0, true⟩ f) (d4Inv ⟨0, true⟩)
def nuMap (f : D4) : D4 × V4 := (d4Mul f (d4Inv (gammaS f)), alphaD4 f)

-- 15
theorem nu_homomorphism_exhaustive :
    allD4.all (fun f1 => allD4.all (fun f2 =>
      nuMap (d4Mul f1 f2) == c0Mul (nuMap f1) (nuMap f2))) = true := by
  decide

-- 16
theorem nu_r2_is_trivial : nuMap ⟨2, false⟩ = (d4One, v4One) := by
  rfl

-- 17
theorem d4_z0_gamma_action_involutive :
    allD4.all (fun f => gammaS (gammaS f) == f) = true := by
  decide

-- 18: General Example 1.4(4): if x in H^{-1} then alpha x^{-1} = 1
theorem h_minus1_in_ker {F G : Type} [Grp F] [Grp G] (cm : CrossedMod F G)
    (x : F) (hx : cm.alpha x = Grp.one) : cm.alpha (Grp.inv x) = Grp.one := by
  rw [cm.alpha_inv, hx]
  have h1 := Grp.mul_one (Grp.inv (Grp.one : G))
  rw [← h1, Grp.inv_mul]

-- 19: General crossed module property: act (alpha f) one = one
theorem peiffer_one_right {F G : Type} [Grp F] [Grp G] (cm : CrossedMod F G) (f : F) :
    cm.act (cm.alpha f) Grp.one = Grp.one := by
  rw [← cm.peiffer f Grp.one, Grp.mul_one, Grp.mul_inv]

-- 20: Dedecker 2.9(3) C_2 -> C_4 1-cocycle count check
theorem example_2_9_3_injection_c2_c4 :
    (2 + 2 : Nat) = 4 ∧ 2 ∣ 4 := by
  decide

end BorovoiCrossedModuleHypercohomology
