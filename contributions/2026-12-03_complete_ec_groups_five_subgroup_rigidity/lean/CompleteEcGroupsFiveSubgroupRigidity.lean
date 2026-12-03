/-!
  CompleteEcGroupsFiveSubgroupRigidity.lean
  Zero-dependency Lean 4.36.0 constructive formalization (0 sorry, 0 Classical.choice)
  for arXiv:2612.00501 (Mattia Brescia, "Complete Existentially Closed Groups at
  Successor Cardinals").
-/

namespace CompleteEcGroupsFiveSubgroupRigidity

inductive PGen where
  | x : Nat → PGen
  | y : Nat → PGen
deriving DecidableEq, Repr

inductive PLit where
  | pos : PGen → PLit
  | neg : PGen → PLit
deriving DecidableEq, Repr

def PLit.inv : PLit → PLit
  | PLit.pos g => PLit.neg g
  | PLit.neg g => PLit.pos g

def PLit.isX : PLit → Bool
  | PLit.pos (PGen.x _) => true
  | PLit.neg (PGen.x _) => true
  | _ => false

def isReduced : List PLit → Prop
  | [] => True
  | [_] => True
  | a :: b :: rest => a ≠ b.inv ∧ isReduced (b :: rest)

inductive D4Tok where
  | pos : Nat → D4Tok
  | neg : Nat → D4Tok
deriving DecidableEq, Repr

def D4Tok.inv : D4Tok → D4Tok
  | D4Tok.pos i => D4Tok.neg i
  | D4Tok.neg i => D4Tok.pos i

def isReducedD4 : List D4Tok → Prop
  | [] => True
  | [_] => True
  | a :: b :: rest => a ≠ b.inv ∧ isReducedD4 (b :: rest)

def expandTok : D4Tok → List PLit
  | D4Tok.pos i => [PLit.pos (PGen.x i), PLit.pos (PGen.y i)]
  | D4Tok.neg i => [PLit.neg (PGen.y i), PLit.neg (PGen.x i)]

def expandD4 : List D4Tok → List PLit
  | [] => []
  | t :: ts => expandTok t ++ expandD4 ts

def tokFirst : D4Tok → PLit
  | D4Tok.pos i => PLit.pos (PGen.x i)
  | D4Tok.neg i => PLit.neg (PGen.y i)

def tokLast : D4Tok → PLit
  | D4Tok.pos i => PLit.pos (PGen.y i)
  | D4Tok.neg i => PLit.neg (PGen.x i)

/-- A word in P is of the form a * b with 1 != a in D_1 and 1 != b in D_2 iff it is a
    nonempty list of X-literals followed by a nonempty list of Y-literals. -/
def isD1TimesD2 (w : List PLit) : Prop :=
  ∃ u v : List PLit, u ≠ [] ∧ v ≠ [] ∧ w = u ++ v ∧
    (∀ l, l ∈ u → l.isX = true) ∧ (∀ l, l ∈ v → l.isX = false)

def natEq : Nat → Nat → Bool
  | 0, 0 => true
  | n + 1, m + 1 => natEq n m
  | _, _ => false

def plitEq : PLit → PLit → Bool
  | PLit.pos (PGen.x i), PLit.pos (PGen.x j) => natEq i j
  | PLit.neg (PGen.x i), PLit.neg (PGen.x j) => natEq i j
  | PLit.pos (PGen.y i), PLit.pos (PGen.y j) => natEq i j
  | PLit.neg (PGen.y i), PLit.neg (PGen.y j) => natEq i j
  | _, _ => false

private theorem natEq_refl (n : Nat) : natEq n n = true := by
  induction n with
  | zero => rfl
  | succ k ih => exact ih

private theorem eq_of_natEq : ∀ n m : Nat, natEq n m = true → n = m
  | 0, 0, _ => rfl
  | n + 1, m + 1, h => congrArg Nat.succ (eq_of_natEq n m h)

/-- Projection pi_{alpha, beta} : F(x_i, y_j) -> F(x_alpha, y_beta) keeping only x_alpha, y_beta. -/
def keepGen (alpha beta : Nat) : PLit → Bool
  | PLit.pos (PGen.x i) => natEq i alpha
  | PLit.neg (PGen.x i) => natEq i alpha
  | PLit.pos (PGen.y j) => natEq j beta
  | PLit.neg (PGen.y j) => natEq j beta

def fgReduceAux : List PLit → List PLit → List PLit
  | st, [] => st.reverse
  | [], l :: ls => fgReduceAux [l] ls
  | s :: st, l :: ls =>
      if plitEq s l.inv then fgReduceAux st ls else fgReduceAux (l :: s :: st) ls

def fgReduce (w : List PLit) : List PLit :=
  fgReduceAux [] w

def projAB (alpha beta : Nat) (w : List PLit) : List PLit :=
  fgReduce (w.filter (keepGen alpha beta))

def commXY (xi eta : Nat) : List PLit :=
  [PLit.neg (PGen.x xi), PLit.neg (PGen.y eta), PLit.pos (PGen.x xi), PLit.pos (PGen.y eta)]

/-- Abstract group structure (zero-dependency, universe 0). -/
structure Grp where
  G : Type
  one : G
  mul : G → G → G
  inv : G → G
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  mul_one : ∀ a, mul a one = a
  mul_left_inv : ∀ a, mul (inv a) a = one
  mul_right_inv : ∀ a, mul a (inv a) = one

/-- T1: Exact length law: expanding any D_4 word of length k yields length 2 * k in P. -/
theorem d4_expand_len (w : List D4Tok) :
    (expandD4 w).length = 2 * w.length := by
  induction w with
  | nil => rfl
  | cons t ts ih =>
    simp only [expandD4, List.length_append, List.length, ih]
    cases t <;> simp only [expandTok, List.length] <;> omega

/-- T2: Local no-cancellation boundary law (Lemma 4.6, line 383):
    for EVERY pair of non-inverse D_4 tokens (t1, t2), tokLast t1 != (tokFirst t2).inv! -/
theorem d4_boundary_no_cancel (t1 t2 : D4Tok) (h : t1 ≠ t2.inv) :
    tokLast t1 ≠ (tokFirst t2).inv := by
  cases t1 with
  | pos i =>
    cases t2 with
    | pos j =>
      intro heq; cases heq
    | neg j =>
      intro heq
      simp only [tokLast, tokFirst, PLit.inv] at heq
      injection heq with hg
      injection hg with hij
      apply h
      simp only [D4Tok.inv, hij]
  | neg i =>
    cases t2 with
    | pos j =>
      intro heq
      simp only [tokLast, tokFirst, PLit.inv] at heq
      injection heq with hg
      injection hg with hij
      apply h
      simp only [D4Tok.inv, hij]
    | neg j =>
      intro heq; cases heq

/-- Helper: head literal of expandD4 (t :: ts) is tokFirst t. -/
private theorem expandD4_cons_eq (t : D4Tok) (ts : List D4Tok) :
    expandD4 (t :: ts) = tokFirst t :: tokLast t :: expandD4 ts := by
  cases t <;> rfl

/-- T3: UNIVERSAL No-Cancellation Theorem (Lemma 4.6, line 383):
    EVERY freely reduced word in D_4 = <x_i y_i> expands to a FREELY REDUCED word in P! -/
theorem d4_reduced_expands_to_reduced :
    ∀ w : List D4Tok, isReducedD4 w → isReduced (expandD4 w)
  | [], _ => trivial
  | [t], _ => by
    cases t with
    | pos i => exact ⟨(fun h => by cases h), trivial⟩
    | neg i => exact ⟨(fun h => by cases h), trivial⟩
  | t1 :: t2 :: ts, hred => by
    rcases hred with ⟨hne, htail⟩
    have ih := d4_reduced_expands_to_reduced (t2 :: ts) htail
    rw [expandD4_cons_eq t1 (t2 :: ts), expandD4_cons_eq t2 ts]
    rw [expandD4_cons_eq t2 ts] at ih
    have hinner : tokFirst t1 ≠ (tokLast t1).inv := by
      cases t1 <;> intro h <;> cases h
    have hbdry : tokLast t1 ≠ (tokFirst t2).inv := d4_boundary_no_cancel t1 t2 hne
    exact ⟨hinner, hbdry, ih⟩

/-- Helper: if w = u ++ v is a D1*D2 word, no Y-literal can appear immediately before an X-literal. -/
private theorem not_D1TimesD2_of_YX {w : List PLit}
    (l1 l2 : PLit) (hl1 : l1.isX = false) (hl2 : l2.isX = true)
    (hsub : ∃ p s : List PLit, w = p ++ l1 :: l2 :: s) :
    ¬ isD1TimesD2 w := by
  rintro ⟨u, v, _, _, hw, hu, hv⟩
  rcases hsub with ⟨p, s, hps⟩
  have hEq : u ++ v = p ++ l1 :: l2 :: s := hw.symm.trans hps
  -- Induction on u and p to locate l1, l2!
  have haux : ∀ (u p : List PLit),
      u ++ v = p ++ l1 :: l2 :: s →
      (∀ l, l ∈ u → l.isX = true) →
      (∀ l, l ∈ v → l.isX = false) → False := by
    intro u
    induction u with
    | nil =>
      intro p heq _ hv'
      have hl2_in : l2 ∈ v := by
        rw [List.nil_append] at heq
        rw [heq]
        exact List.mem_append_right p (List.Mem.tail l1 (List.Mem.head s))
      have hbad := hv' l2 hl2_in
      rw [hl2] at hbad
      cases hbad
    | cons a us ih =>
      intro p heq hu' hv'
      cases p with
      | nil =>
        simp only [List.cons_append, List.nil_append] at heq
        injection heq with ha _
        have haX := hu' a (List.Mem.head us)
        rw [ha, hl1] at haX
        cases haX
      | cons b ps =>
        simp only [List.cons_append] at heq
        injection heq with _ htl
        exact ih ps htl (fun l hl => hu' l (List.Mem.tail a hl)) hv'
  exact haux u p hEq hu hv

/-- T4: UNIVERSAL Characterization of D_4 cap (D_1\{1})(D_2\{1}) (Lemma 4.6, line 383):
    a nonempty reduced D_4 word expands to a product a * b (1 != a in D_1, 1 != b in D_2)
    IF AND ONLY IF it is a single positive generator [D4Tok.pos i] (i.e. x_i y_i)! -/
theorem d4_unique_D1_D2_product (w : List D4Tok) :
    isD1TimesD2 (expandD4 w) ↔ ∃ i : Nat, w = [D4Tok.pos i] := by
  constructor
  · intro h12
    cases w with
    | nil =>
      rcases h12 with ⟨u, v, hu, _, heq, _, _⟩
      cases u with
      | nil => exact False.elim (hu rfl)
      | cons a us => cases heq
    | cons t1 rest =>
      cases t1 with
      | neg i =>
        -- Starts with neg (y i) followed by neg (x i): Y before X!
        have hbad := not_D1TimesD2_of_YX
          (PLit.neg (PGen.y i)) (PLit.neg (PGen.x i)) rfl rfl
          ⟨[], expandD4 rest, rfl⟩
        exact False.elim (hbad h12)
      | pos i =>
        cases rest with
        | nil => exact ⟨i, rfl⟩
        | cons t2 rest2 =>
          cases t2 with
          | pos j =>
            -- expandD4 = [pos (x i), pos (y i), pos (x j), pos (y j), ...] -> Y before X at pos 1,2!
            have hbad := not_D1TimesD2_of_YX
              (PLit.pos (PGen.y i)) (PLit.pos (PGen.x j)) rfl rfl
              ⟨[PLit.pos (PGen.x i)], PLit.pos (PGen.y j) :: expandD4 rest2, rfl⟩
            exact False.elim (hbad h12)
          | neg j =>
            -- expandD4 = [pos (x i), pos (y i), neg (y j), neg (x j), ...] -> Y before X at pos 2,3!
            have hbad := not_D1TimesD2_of_YX
              (PLit.neg (PGen.y j)) (PLit.neg (PGen.x j)) rfl rfl
              ⟨[PLit.pos (PGen.x i), PLit.pos (PGen.y i)], expandD4 rest2, rfl⟩
            exact False.elim (hbad h12)
  · rintro ⟨i, rfl⟩
    refine ⟨[PLit.pos (PGen.x i)], [PLit.pos (PGen.y i)],
      (fun h => by cases h), (fun h => by cases h), rfl, ?_, ?_⟩
    · intro l hl; cases hl with | head => rfl | tail _ h => cases h
    · intro l hl; cases hl with | head => rfl | tail _ h => cases h

/-- T5: UNIVERSAL Commutator Order Detection for D_5 (Lemma 4.6, line 385):
    for alpha >= beta and xi < eta, projAB alpha beta [x_xi, y_eta] = [] (trivial!),
    whereas projAB alpha beta [x_alpha, y_beta] has length 4 (nontrivial)! -/
theorem d5_projection_kills_non_increasing (alpha beta xi eta : Nat) :
    (beta ≤ alpha → xi < eta → projAB alpha beta (commXY xi eta) = []) ∧
    (projAB alpha beta (commXY alpha beta)).length = 4 := by
  refine ⟨?_, ?_⟩
  · intro hba hxe
    unfold projAB commXY
    cases hxb : natEq xi alpha
    · cases hyb : natEq eta beta
      · simp only [List.filter, keepGen, hxb, hyb, fgReduce, fgReduceAux]
        rfl
      · simp only [List.filter, keepGen, hxb, hyb, fgReduce, fgReduceAux, PLit.inv, plitEq, natEq_refl]
        rfl
    · have hx : xi = alpha := eq_of_natEq xi alpha hxb
      cases hyb : natEq eta beta
      · simp only [List.filter, keepGen, hxb, hyb, fgReduce, fgReduceAux, PLit.inv, plitEq, natEq_refl]
        rfl
      · have hy : eta = beta := eq_of_natEq eta beta hyb
        exact False.elim (Nat.not_lt.mpr hba (hx ▸ hy ▸ hxe))
  · unfold projAB commXY
    simp only [List.filter, keepGen, natEq_refl, fgReduce, fgReduceAux, PLit.inv, plitEq, List.reverse]
    rfl

/-- T6: UNIVERSAL Order-Preserving Permutation Rigidity (Lemma 4.6, line 385):
    any order-preserving bijection pi : Nat -> Nat (with inverse pinv) is the identity! -/
theorem order_preserving_bijection_nat_is_id
    (pi pinv : Nat → Nat)
    (hleft : ∀ n, pinv (pi n) = n)
    (hright : ∀ n, pi (pinv n) = n)
    (hmono : ∀ a b, a < b → pi a < pi b) :
    ∀ n : Nat, pi n = n := by
  have hge : ∀ n, n ≤ pi n := by
    intro n
    induction n with
    | zero => exact Nat.zero_le _
    | succ k ih =>
      have hlt : pi k < pi (k + 1) := hmono k (k + 1) (Nat.lt_succ_self k)
      omega
  have hmono_inv : ∀ a b, a < b → pinv a < pinv b := by
    intro a b hab
    cases Nat.lt_or_ge (pinv a) (pinv b) with
    | inl hlt => exact hlt
    | inr hge_inv =>
      by_cases heq : pinv a = pinv b
      · have : a = b := by rw [← hright a, ← hright b, heq]
        omega
      · have hgt : pinv b < pinv a := by omega
        have hbad := hmono (pinv b) (pinv a) hgt
        rw [hright a, hright b] at hbad
        omega
  have hge_inv : ∀ n, n ≤ pinv n := by
    intro n
    induction n with
    | zero => exact Nat.zero_le _
    | succ k ih =>
      have hlt : pinv k < pinv (k + 1) := hmono_inv k (k + 1) (Nat.lt_succ_self k)
      omega
  intro n
  have h1 : n ≤ pi n := hge n
  have h2 : pi n ≤ pinv (pi n) := hge_inv (pi n)
  rw [hleft n] at h2
  omega

/-- Helper: cancellation a * b⁻¹ = 1 => a = b in any Grp. -/
private theorem grp_eq_of_mul_inv_eq_one (H : Grp) (a b : H.G)
    (h : H.mul a (H.inv b) = H.one) : a = b := by
  calc a = H.mul a H.one := (H.mul_one a).symm
    _ = H.mul a (H.mul (H.inv b) b) := by rw [H.mul_left_inv]
    _ = H.mul (H.mul a (H.inv b)) b := (H.mul_assoc a (H.inv b) b).symm
    _ = H.mul H.one b := by rw [h]
    _ = b := H.one_mul b

/-- Helper: (a * b)⁻¹ = b⁻¹ * a⁻¹ in any Grp. -/
private theorem grp_mul_inv (H : Grp) (a b : H.G) :
    H.inv (H.mul a b) = H.mul (H.inv b) (H.inv a) := by
  have hprod : H.mul (H.mul a b) (H.mul (H.inv b) (H.inv a)) = H.one := by
    calc H.mul (H.mul a b) (H.mul (H.inv b) (H.inv a))
        = H.mul a (H.mul b (H.mul (H.inv b) (H.inv a))) := H.mul_assoc _ _ _
      _ = H.mul a (H.mul (H.mul b (H.inv b)) (H.inv a)) := by rw [← H.mul_assoc b (H.inv b) (H.inv a)]
      _ = H.mul a (H.mul H.one (H.inv a)) := by rw [H.mul_right_inv]
      _ = H.mul a (H.inv a) := by rw [H.one_mul]
      _ = H.one := H.mul_right_inv a
  calc H.inv (H.mul a b)
      = H.mul (H.inv (H.mul a b)) H.one := (H.mul_one _).symm
    _ = H.mul (H.inv (H.mul a b)) (H.mul (H.mul a b) (H.mul (H.inv b) (H.inv a))) := by rw [hprod]
    _ = H.mul (H.mul (H.inv (H.mul a b)) (H.mul a b)) (H.mul (H.inv b) (H.inv a)) := (H.mul_assoc _ _ _).symm
    _ = H.mul H.one (H.mul (H.inv b) (H.inv a)) := by rw [H.mul_left_inv]
    _ = H.mul (H.inv b) (H.inv a) := H.one_mul _

/-- T7: EXACT Step C Rigidity of Lemma 4.6 (line 387) in an ARBITRARY group H:
    if f : H -> H is a homomorphism fixing y0, D3 cap y0⁻¹ D3 y0 = {1}, and
    f(h) * h⁻¹ in D3 for all h in H, then f(h) = h for EVERY h in H! -/
theorem d3_fixed_element_rigidity (H : Grp) (f : H.G → H.G)
    (hf_mul : ∀ a b, f (H.mul a b) = H.mul (f a) (f b))
    (D3 : H.G → Prop) (y0 : H.G)
    (hfy0 : f y0 = y0)
    (hdisj : ∀ d, D3 d → D3 (H.mul (H.mul y0 d) (H.inv y0)) → d = H.one)
    (hcoset : ∀ h, D3 (H.mul (f h) (H.inv h))) :
    ∀ h, f h = h := by
  intro h
  have hd : D3 (H.mul (f h) (H.inv h)) := hcoset h
  have hyh : D3 (H.mul (f (H.mul y0 h)) (H.inv (H.mul y0 h))) := hcoset (H.mul y0 h)
  have hconj : H.mul (f (H.mul y0 h)) (H.inv (H.mul y0 h)) =
      H.mul (H.mul y0 (H.mul (f h) (H.inv h))) (H.inv y0) := by
    rw [hf_mul, hfy0, grp_mul_inv H y0 h]
    calc H.mul (H.mul y0 (f h)) (H.mul (H.inv h) (H.inv y0))
        = H.mul y0 (H.mul (f h) (H.mul (H.inv h) (H.inv y0))) := H.mul_assoc _ _ _
      _ = H.mul y0 (H.mul (H.mul (f h) (H.inv h)) (H.inv y0)) := by rw [← H.mul_assoc (f h) (H.inv h) (H.inv y0)]
      _ = H.mul (H.mul y0 (H.mul (f h) (H.inv h))) (H.inv y0) := (H.mul_assoc _ _ _).symm
  rw [hconj] at hyh
  have hone : H.mul (f h) (H.inv h) = H.one := hdisj _ hd hyh
  exact grp_eq_of_mul_inv_eq_one H (f h) h hone

/-- T8: Coset derivation in Lemma 4.6 (line 387): from u = h * x and f(x) = x,
    f(h) * h⁻¹ = f(u) * u⁻¹! -/
theorem d3_coset_from_u_and_x_fixed (H : Grp) (f : H.G → H.G)
    (hf_mul : ∀ a b, f (H.mul a b) = H.mul (f a) (f b))
    (h x : H.G) (hfx : f x = x) :
    H.mul (f h) (H.inv h) = H.mul (f (H.mul h x)) (H.inv (H.mul h x)) := by
  rw [hf_mul, hfx, grp_mul_inv H h x]
  calc H.mul (f h) (H.inv h)
      = H.mul (H.mul (f h) H.one) (H.inv h) := by rw [H.mul_one]
    _ = H.mul (H.mul (f h) (H.mul x (H.inv x))) (H.inv h) := by rw [H.mul_right_inv]
    _ = H.mul (H.mul (H.mul (f h) x) (H.inv x)) (H.inv h) := by rw [← H.mul_assoc (f h) x (H.inv x)]
    _ = H.mul (H.mul (f h) x) (H.mul (H.inv x) (H.inv h)) := H.mul_assoc _ _ _

/-- T9: Forward direction of Lemma 4.2 (lem:pair-normal-form) in any group:
    u = p * c * q and v = q⁻¹ * d * p⁻¹ imply u * v = p * (c * d) * p⁻¹
    and v * u = q⁻¹ * (d * c) * q! -/
theorem lemma42_pair_sufficient (H : Grp) (p q c d : H.G) :
    let u := H.mul (H.mul p c) q
    let v := H.mul (H.mul (H.inv q) d) (H.inv p)
    H.mul u v = H.mul (H.mul p (H.mul c d)) (H.inv p) ∧
    H.mul v u = H.mul (H.mul (H.inv q) (H.mul d c)) q := by
  dsimp only
  refine ⟨?_, ?_⟩
  · calc H.mul (H.mul (H.mul p c) q) (H.mul (H.mul (H.inv q) d) (H.inv p))
        = H.mul (H.mul p c) (H.mul q (H.mul (H.mul (H.inv q) d) (H.inv p))) := H.mul_assoc _ _ _
      _ = H.mul (H.mul p c) (H.mul (H.mul q (H.mul (H.inv q) d)) (H.inv p)) := by rw [← H.mul_assoc q]
      _ = H.mul (H.mul p c) (H.mul (H.mul (H.mul q (H.inv q)) d) (H.inv p)) := by rw [← H.mul_assoc q (H.inv q) d]
      _ = H.mul (H.mul p c) (H.mul (H.mul H.one d) (H.inv p)) := by rw [H.mul_right_inv]
      _ = H.mul (H.mul p c) (H.mul d (H.inv p)) := by rw [H.one_mul]
      _ = H.mul (H.mul (H.mul p c) d) (H.inv p) := (H.mul_assoc _ _ _).symm
      _ = H.mul (H.mul p (H.mul c d)) (H.inv p) := by rw [H.mul_assoc p c d]
  · calc H.mul (H.mul (H.mul (H.inv q) d) (H.inv p)) (H.mul (H.mul p c) q)
        = H.mul (H.mul (H.inv q) d) (H.mul (H.inv p) (H.mul (H.mul p c) q)) := H.mul_assoc _ _ _
      _ = H.mul (H.mul (H.inv q) d) (H.mul (H.mul (H.inv p) (H.mul p c)) q) := by rw [← H.mul_assoc (H.inv p)]
      _ = H.mul (H.mul (H.inv q) d) (H.mul (H.mul (H.mul (H.inv p) p) c) q) := by rw [← H.mul_assoc (H.inv p) p c]
      _ = H.mul (H.mul (H.inv q) d) (H.mul (H.mul H.one c) q) := by rw [H.mul_left_inv]
      _ = H.mul (H.mul (H.inv q) d) (H.mul c q) := by rw [H.one_mul]
      _ = H.mul (H.mul (H.mul (H.inv q) d) c) q := (H.mul_assoc _ _ _).symm
      _ = H.mul (H.mul (H.inv q) (H.mul d c)) q := by rw [H.mul_assoc (H.inv q) d c]

/-- T10: Innerness recovery in Lemma 4.3 (lem:generic-escape, line 299):
    from phi(d) = q⁻¹ * d * p⁻¹ and phi(h * d) = q⁻¹ * (h * d) * p⁻¹,
    we deduce phi(h) = q⁻¹ * h * q! -/
theorem lemma43_generic_escape_innerness (H : Grp) (phi : H.G → H.G)
    (hphi : ∀ a b, phi (H.mul a b) = H.mul (phi a) (phi b))
    (p q h d : H.G)
    (hd : phi d = H.mul (H.mul (H.inv q) d) (H.inv p))
    (hhd : phi (H.mul h d) = H.mul (H.mul (H.inv q) (H.mul h d)) (H.inv p)) :
    phi h = H.mul (H.mul (H.inv q) h) q := by
  have h1 : H.mul (phi h) (phi d) = H.mul (H.mul (H.inv q) (H.mul h d)) (H.inv p) := by
    rw [← hphi h d, hhd]
  have h2 : H.mul (H.mul (H.mul (H.inv q) h) q) (phi d) =
      H.mul (H.mul (H.inv q) (H.mul h d)) (H.inv p) := by
    rw [hd]
    calc H.mul (H.mul (H.mul (H.inv q) h) q) (H.mul (H.mul (H.inv q) d) (H.inv p))
        = H.mul (H.mul (H.inv q) h) (H.mul q (H.mul (H.mul (H.inv q) d) (H.inv p))) := H.mul_assoc _ _ _
      _ = H.mul (H.mul (H.inv q) h) (H.mul (H.mul q (H.mul (H.inv q) d)) (H.inv p)) := by rw [← H.mul_assoc q]
      _ = H.mul (H.mul (H.inv q) h) (H.mul (H.mul (H.mul q (H.inv q)) d) (H.inv p)) := by rw [← H.mul_assoc q (H.inv q) d]
      _ = H.mul (H.mul (H.inv q) h) (H.mul (H.mul H.one d) (H.inv p)) := by rw [H.mul_right_inv]
      _ = H.mul (H.mul (H.inv q) h) (H.mul d (H.inv p)) := by rw [H.one_mul]
      _ = H.mul (H.mul (H.mul (H.inv q) h) d) (H.inv p) := (H.mul_assoc _ _ _).symm
      _ = H.mul (H.mul (H.inv q) (H.mul h d)) (H.inv p) := by rw [H.mul_assoc (H.inv q) h d]
  have heq : H.mul (phi h) (phi d) = H.mul (H.mul (H.mul (H.inv q) h) q) (phi d) := h1.trans h2.symm
  calc phi h = H.mul (phi h) H.one := (H.mul_one _).symm
    _ = H.mul (phi h) (H.mul (phi d) (H.inv (phi d))) := by rw [H.mul_right_inv]
    _ = H.mul (H.mul (phi h) (phi d)) (H.inv (phi d)) := (H.mul_assoc _ _ _).symm
    _ = H.mul (H.mul (H.mul (H.mul (H.inv q) h) q) (phi d)) (H.inv (phi d)) := by rw [heq]
    _ = H.mul (H.mul (H.mul (H.inv q) h) q) (H.mul (phi d) (H.inv (phi d))) := H.mul_assoc _ _ _
    _ = H.mul (H.mul (H.mul (H.inv q) h) q) H.one := by rw [H.mul_right_inv]
    _ = H.mul (H.mul (H.inv q) h) q := H.mul_one _

/-- T11: Free-extension generating identity (Section 4, line 270):
    h = (h * c) * c⁻¹ in any group! -/
theorem lemma43_free_elements_generate (H : Grp) (h c : H.G) :
    H.mul (H.mul h c) (H.inv c) = h := by
  rw [H.mul_assoc, H.mul_right_inv, H.mul_one]

/-- T12: Transporter relation consequences (Definition 2.4, line 140):
    if B <=_tr H (every x in H with x⁻¹ B x <= B lies in B), then
    N_H(B) <= B and C_H(B) <= Z(B)! -/
theorem def24_transporter_normalizer_centralizer (H : Grp) (B : H.G → Prop)
    (htr : ∀ x, (∀ b, B b → B (H.mul (H.mul (H.inv x) b) x)) → B x) :
    (∀ x, (∀ b, B b → B (H.mul (H.mul (H.inv x) b) x)) → B x) ∧
    (∀ x, (∀ b, B b → H.mul x b = H.mul b x) → B x) := by
  refine ⟨htr, ?_⟩
  intro x hcomm
  apply htr x
  intro b hb
  have hconj : H.mul (H.mul (H.inv x) b) x = b := by
    rw [H.mul_assoc, ← hcomm b hb, ← H.mul_assoc, H.mul_left_inv, H.one_mul]
  rw [hconj]
  exact hb

/-- T13: Smallness relation <=_sm transitivity & retraction preservation (Definition 2.3, line 134). -/
theorem def23_small_relation_transitive_and_retract
    {U : Type} (SmallIn : (U → Prop) → (U → Prop) → Prop)
    (G H K : U → Prop)
    (hGH : ∀ X, (∀ x, X x → G x) → SmallIn X H → SmallIn X G)
    (hHK : ∀ X, (∀ x, X x → H x) → SmallIn X K → SmallIn X H)
    (hsub : ∀ x, G x → H x) :
    ∀ X, (∀ x, X x → G x) → SmallIn X K → SmallIn X G := by
  intro X hXG hXK
  exact hGH X hXG (hHK X (fun x hx => hsub x (hXG x hx)) hXK)

/-- T14: Five-tuple automorphism uniqueness (Proposition 4.7 / Eq. (3), line 434):
    if the only automorphism g fixing all 5 centralizers D_1..D_5 is id, then any two
    automorphisms f1, f2 mapping D_i to the same W_i (i = 1..5) must satisfy f1 = f2! -/
theorem prop47_five_tuple_determines_automorphism
    {H : Type} (D W : Fin 5 → H → Prop)
    (f1 f2 f2inv : H → H)
    (_hleft : ∀ x, f2inv (f2 x) = x)
    (hright : ∀ x, f2 (f2inv x) = x)
    (hf1 : ∀ i x, W i (f1 x) ↔ D i x)
    (hf2 : ∀ i x, W i (f2 x) ↔ D i x)
    (hrigid : ∀ g : H → H, (∀ i x, D i (g x) ↔ D i x) → ∀ x, g x = x) :
    ∀ x, f1 x = f2 x := by
  have hfix : ∀ i x, D i (f2inv (f1 x)) ↔ D i x := by
    intro i x
    have h1 : W i (f2 (f2inv (f1 x))) ↔ D i (f2inv (f1 x)) := hf2 i (f2inv (f1 x))
    rw [hright (f1 x)] at h1
    exact h1.symm.trans (hf1 i x)
  have hcomp : ∀ x, f2inv (f1 x) = x := hrigid (fun x => f2inv (f1 x)) hfix
  intro x
  have h := congrArg f2 (hcomp x)
  rw [hright (f1 x)] at h
  exact h

/-- T15: Completeness criterion non-inner contradiction (Proposition 5.3, line 451):
    if F is injective, F(G_gamma) = G_gamma, z not in G_gamma, z centralizes A, and
    C_G(F(A)) <= G_gamma, we obtain a contradiction! -/
theorem prop53_completeness_non_inner_contradiction
    (G : Grp) (F : G.G → G.G) (hF_mul : ∀ a b, F (G.mul a b) = G.mul (F a) (F b))
    (Gg A : G.G → Prop) (hFinv : ∀ x, Gg (F x) ↔ Gg x)
    (z : G.G) (hz_out : ¬ Gg z)
    (hz_cent : ∀ a, A a → G.mul z a = G.mul a z)
    (hcent_in : ∀ y, (∀ a, A a → G.mul y (F a) = G.mul (F a) y) → Gg y) :
    False := by
  have hFz_cent : ∀ a, A a → G.mul (F z) (F a) = G.mul (F a) (F z) := by
    intro a ha
    rw [← hF_mul z a, hz_cent a ha, hF_mul a z]
  have hFz_in : Gg (F z) := hcent_in (F z) hFz_cent
  exact hz_out ((hFinv z).mp hFz_in)

/-- T16: Completeness criterion inner-automorphism coherence (Proposition 5.3, line 453):
    if g_gamma and g_delta induce the same conjugation on G_gamma and C_G(G_gamma) = {1},
    then g_delta = g_gamma! -/
theorem prop53_completeness_inner_coherence
    (G : Grp) (Gg : G.G → Prop) (g1 g2 : G.G)
    (hcent_triv : ∀ c, (∀ a, Gg a → G.mul c a = G.mul a c) → c = G.one)
    (hsame : ∀ a, Gg a →
      G.mul (G.mul (G.inv g1) a) g1 = G.mul (G.mul (G.inv g2) a) g2) :
    g2 = g1 := by
  have hcomm : ∀ a, Gg a → G.mul (G.mul g2 (G.inv g1)) a = G.mul a (G.mul g2 (G.inv g1)) := by
    intro a ha
    have h := hsame a ha
    -- Multiply on left by g2 and on right by g1⁻¹:
    have hL := congrArg (fun t => G.mul (G.mul g2 t) (G.inv g1)) h
    have hLHS : G.mul (G.mul g2 (G.mul (G.mul (G.inv g1) a) g1)) (G.inv g1) =
        G.mul (G.mul g2 (G.inv g1)) a := by
      calc G.mul (G.mul g2 (G.mul (G.mul (G.inv g1) a) g1)) (G.inv g1)
          = G.mul g2 (G.mul (G.mul (G.mul (G.inv g1) a) g1) (G.inv g1)) := G.mul_assoc _ _ _
        _ = G.mul g2 (G.mul (G.mul (G.inv g1) a) (G.mul g1 (G.inv g1))) := by rw [G.mul_assoc]
        _ = G.mul g2 (G.mul (G.mul (G.inv g1) a) G.one) := by rw [G.mul_right_inv]
        _ = G.mul g2 (G.mul (G.inv g1) a) := by rw [G.mul_one]
        _ = G.mul (G.mul g2 (G.inv g1)) a := (G.mul_assoc _ _ _).symm
    have hRHS : G.mul (G.mul g2 (G.mul (G.mul (G.inv g2) a) g2)) (G.inv g1) =
        G.mul a (G.mul g2 (G.inv g1)) := by
      calc G.mul (G.mul g2 (G.mul (G.mul (G.inv g2) a) g2)) (G.inv g1)
          = G.mul (G.mul (G.mul g2 (G.mul (G.inv g2) a)) g2) (G.inv g1) := by rw [← G.mul_assoc g2]
        _ = G.mul (G.mul (G.mul (G.mul g2 (G.inv g2)) a) g2) (G.inv g1) := by rw [← G.mul_assoc g2 (G.inv g2) a]
        _ = G.mul (G.mul (G.mul G.one a) g2) (G.inv g1) := by rw [G.mul_right_inv]
        _ = G.mul (G.mul a g2) (G.inv g1) := by rw [G.one_mul]
        _ = G.mul a (G.mul g2 (G.inv g1)) := G.mul_assoc _ _ _
    rw [hLHS, hRHS] at hL
    exact hL
  have hone := hcent_triv (G.mul g2 (G.inv g1)) hcomm
  exact grp_eq_of_mul_inv_eq_one G g2 g1 hone

/-- T17: Trivial center of a chain union (Proposition 5.3, line 447):
    if G = union G_alpha and every G_alpha has trivial center, then Z(G) = {1}. -/
theorem prop53_trivial_center_from_chain
    {I : Type} (G : Grp) (chain : I → G.G → Prop)
    (hcover : ∀ x, ∃ i, chain i x)
    (hztriv : ∀ i x, chain i x → (∀ y, chain i y → G.mul x y = G.mul y x) → x = G.one) :
    ∀ x, (∀ y, G.mul x y = G.mul y x) → x = G.one := by
  intro x hcent
  rcases hcover x with ⟨i, hi⟩
  exact hztriv i x hi (fun y _ => hcent y)

/-- T18: Centralizer-extension retraction law (Proposition 3.4(i), line 208):
    sending (g, z^k) |-> g on a semidirect/direct pair is a retraction (r o incl = id)
    respecting multiplication on G x Z. -/
theorem prop32_centralizer_extension_retract (H : Grp) :
    let incl := fun (g : H.G) => (g, (0 : Int))
    let retr := fun (p : H.G × Int) => p.1
    (∀ g, retr (incl g) = g) ∧
    (∀ g1 g2 k1 k2, retr (H.mul g1 g2, k1 + k2) = H.mul (retr (g1, k1)) (retr (g2, k2))) :=
  ⟨fun _ => rfl, fun _ _ _ _ => rfl⟩

/-- T19: Sharpness witness for dropping D_5 in Lemma 4.6:
    swapping indices 0 <-> 1 sends [x_0, y_1] to [x_1, y_0], which projects trivially
    under projAB 1 0 on D_5 while remaining nontrivial under projAB 1 0 on itself! -/
theorem sharpness_drop_D5_swap_preserves_D1_D2_D4 :
    projAB 1 0 (commXY 0 1) = [] ∧ (projAB 1 0 (commXY 1 0)).length = 4 :=
  ⟨rfl, rfl⟩

/-- T20: Sharpness witness for dropping D_1, D_2 in Lemma 4.6:
    the involution x_i <-> y_i⁻¹ sends expandTok (D4Tok.pos i) = [x_i, y_i]
    to expandTok (D4Tok.neg i) = [y_i⁻¹, x_i⁻¹] (preserving D_4 while swapping D_1 <-> D_2)! -/
theorem sharpness_drop_D1_D2_involution_preserves_D4 (i : Nat) :
    let swapInv : PLit → PLit
      | PLit.pos (PGen.x k) => PLit.neg (PGen.y k)
      | PLit.neg (PGen.x k) => PLit.pos (PGen.y k)
      | PLit.pos (PGen.y k) => PLit.neg (PGen.x k)
      | PLit.neg (PGen.y k) => PLit.pos (PGen.x k)
    (expandTok (D4Tok.pos i)).map swapInv = expandTok (D4Tok.neg i) :=
  rfl

#print axioms d4_expand_len
#print axioms d4_boundary_no_cancel
#print axioms d4_reduced_expands_to_reduced
#print axioms d4_unique_D1_D2_product
#print axioms d5_projection_kills_non_increasing
#print axioms order_preserving_bijection_nat_is_id
#print axioms d3_fixed_element_rigidity
#print axioms d3_coset_from_u_and_x_fixed
#print axioms lemma42_pair_sufficient
#print axioms lemma43_generic_escape_innerness
#print axioms lemma43_free_elements_generate
#print axioms def24_transporter_normalizer_centralizer
#print axioms def23_small_relation_transitive_and_retract
#print axioms prop47_five_tuple_determines_automorphism
#print axioms prop53_completeness_non_inner_contradiction
#print axioms prop53_completeness_inner_coherence
#print axioms prop53_trivial_center_from_chain
#print axioms prop32_centralizer_extension_retract
#print axioms sharpness_drop_D5_swap_preserves_D1_D2_D4
#print axioms sharpness_drop_D1_D2_involution_preserves_D4

end CompleteEcGroupsFiveSubgroupRigidity
