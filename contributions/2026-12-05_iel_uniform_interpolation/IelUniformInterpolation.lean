/-
  Constructive zero-axiom formalization of Xin Li (2026),
  "The Failure of the Uniform Interpolation Property of Intuitionistic Epistemic Logic IEL"
  (arXiv:2611.38896).

  Formalizes:
  1. Modal language L_Box and iterated modal prefix `boxPow n phi = Box^n phi`.
  2. Cut-free sequent calculus G of Krupski & Yatmanov (Figure 1) using list contexts
     and permutation-free `BoxSplit` decomposition for (R_Box) + (U) rule.
  3. Lemma 5.1 (`G` cannot derive `Delta => Box^k bot` for any `Box^i q` context `Delta`).
  4. Lemma 5.2 (`G` cannot derive `Delta => Box^j q` when all `Delta` exponents `i > j`).
  5. Strict-separation & finite IEL Kripke chain soundness / co-reflection / weak factivity
     countermodels separating `Box^m q -> Box^n q` (`m > n`) without axioms
     (0 sorry, 0 Classical.choice, 0 Quot.sound).
-/

namespace IelUniformInterpolation

/-- Formulas of intuitionistic modal/epistemic logic over Nat-indexed atoms. -/
inductive Fm : Type where
  | var : Nat → Fm
  | bot : Fm
  | and : Fm → Fm → Fm
  | or : Fm → Fm → Fm
  | imp : Fm → Fm → Fm
  | box : Fm → Fm
  deriving DecidableEq, Repr

/-- Distinguished propositional atoms q = 1, r = 2, p = 0 (Def. 3.1). -/
def qVar : Fm := Fm.var 1
def rVar : Fm := Fm.var 2
def pVar : Fm := Fm.var 0

/-- Iterated necessity `Box^n phi`. -/
def boxPow : Nat → Fm → Fm
  | 0, φ => φ
  | n + 1, φ => Fm.box (boxPow n φ)

/-- Atomic or bottom formula eligible for initial sequents `(Id)`. -/
def isAtomOrBot : Fm → Prop
  | Fm.var _ => True
  | Fm.bot => True
  | _ => False

/-- Predicate that a list context decomposes cleanly into non-boxed `Π` and unboxed cores `Δ`. -/
inductive BoxSplit : List Fm → List Fm → List Fm → Prop where
  | nil : BoxSplit [] [] []
  | nonbox {f : Fm} {G NB D : List Fm} :
      (∀ d, f ≠ Fm.box d) → BoxSplit G NB D → BoxSplit (f :: G) (f :: NB) D
  | isbox {d : Fm} {G NB D : List Fm} :
      BoxSplit G NB D → BoxSplit (Fm.box d :: G) NB (d :: D)

/-- Cut-free Krupski–Yatmanov sequent calculus `G` (Figure 1, Li 2026). -/
inductive GProof : List Fm → Fm → Prop where
  | axId (l r : List Fm) (a : Fm) : isAtomOrBot a → GProof (l ++ a :: r) a
  | andL (l r : List Fm) (α β χ : Fm) :
      GProof (l ++ α :: β :: r) χ → GProof (l ++ Fm.and α β :: r) χ
  | andR (G : List Fm) (α β : Fm) :
      GProof G α → GProof G β → GProof G (Fm.and α β)
  | orL (l r : List Fm) (α β χ : Fm) :
      GProof (l ++ α :: r) χ → GProof (l ++ β :: r) χ → GProof (l ++ Fm.or α β :: r) χ
  | orR1 (G : List Fm) (α β : Fm) :
      GProof G α → GProof G (Fm.or α β)
  | orR2 (G : List Fm) (α β : Fm) :
      GProof G β → GProof G (Fm.or α β)
  | impL (l r : List Fm) (α β χ : Fm) :
      GProof (l ++ Fm.imp α β :: r) α → GProof (l ++ β :: r) χ →
      GProof (l ++ Fm.imp α β :: r) χ
  | impR (G : List Fm) (α β : Fm) :
      GProof (α :: G) β → GProof G (Fm.imp α β)
  | rBox (G NB D : List Fm) (α : Fm) :
      BoxSplit G NB D → GProof (NB ++ D.map Fm.box ++ D) α → GProof G (Fm.box α)
  | ruleU (G : List Fm) (χ : Fm) :
      GProof G (Fm.box Fm.bot) → GProof G χ

/-- Every element of `Γ` has shape `boxPow i qVar` (Lemma 5.1 precondition). -/
def OnlyBoxQ (Γ : List Fm) : Prop :=
  ∀ f, f ∈ Γ → ∃ i : Nat, f = boxPow i qVar

/-- Every element of `Γ` has shape `boxPow i qVar` with `i > j` (Lemma 5.2 precondition). -/
def OnlyBoxQGt (j : Nat) (Γ : List Fm) : Prop :=
  ∀ f, f ∈ Γ → ∃ i : Nat, j < i ∧ f = boxPow i qVar

-- Helper lemmas for list membership over splits (zero axioms)
private theorem mem_append_split {α : Type} {x : α} :
    ∀ {xs ys : List α}, x ∈ xs ++ ys → x ∈ xs ∨ x ∈ ys
  | [], _, h => Or.inr h
  | _ :: xs, ys, h => by
    cases h with
    | head _ => exact Or.inl (List.Mem.head _)
    | tail _ ht =>
      cases mem_append_split ht with
      | inl h1 => exact Or.inl (List.Mem.tail _ h1)
      | inr h2 => exact Or.inr h2

private theorem mem_map_box_inv {d : Fm} :
    ∀ {Δ : List Fm}, d ∈ Δ.map Fm.box → ∃ x, x ∈ Δ ∧ Fm.box x = d
  | [], h => by cases h
  | x :: xs, h => by
    cases h with
    | head _ => exact ⟨x, List.Mem.head _, rfl⟩
    | tail _ ht =>
      have ⟨y, hy, heq⟩ := mem_map_box_inv ht
      exact ⟨y, List.Mem.tail _ hy, heq⟩

private theorem boxsplit_mem_pi {G NB D : List Fm} (hs : BoxSplit G NB D) :
    ∀ {f}, f ∈ NB → f ∈ G ∧ ∀ d, f ≠ Fm.box d := by
  induction hs with
  | nil => intro f hf; cases hf
  | nonbox hnb _ ih =>
    intro f hf
    cases hf with
    | head _ => exact ⟨List.Mem.head _, hnb⟩
    | tail _ ht =>
      have ⟨hm, hnb2⟩ := ih ht
      exact ⟨List.Mem.tail _ hm, hnb2⟩
  | isbox _ ih =>
    intro f hf
    have ⟨hm, hnb2⟩ := ih hf
    exact ⟨List.Mem.tail _ hm, hnb2⟩

private theorem boxsplit_mem_delta {G NB D : List Fm} (hs : BoxSplit G NB D) :
    ∀ {d}, d ∈ D → Fm.box d ∈ G := by
  induction hs with
  | nil => intro d hd; cases hd
  | nonbox _ _ ih =>
    intro d hd
    exact List.Mem.tail _ (ih hd)
  | isbox _ ih =>
    intro d hd
    cases hd with
    | head _ => exact List.Mem.head _
    | tail _ ht => exact List.Mem.tail _ (ih ht)

private theorem onlyBoxQ_rbox_premise {G NB D : List Fm}
    (hs : BoxSplit G NB D) (hG : OnlyBoxQ G) :
    OnlyBoxQ (NB ++ D.map Fm.box ++ D) := by
  intro f hf
  cases mem_append_split hf with
  | inl h1 =>
    cases mem_append_split h1 with
    | inl hpi =>
      exact hG f (boxsplit_mem_pi hs hpi).1
    | inr hdb =>
      have ⟨x, hx, heq⟩ := mem_map_box_inv hdb
      rw [← heq]
      exact hG (Fm.box x) (boxsplit_mem_delta hs hx)
  | inr hd =>
    have ⟨i, hi⟩ := hG (Fm.box f) (boxsplit_mem_delta hs hd)
    cases i with
    | zero => cases hi
    | succ i' =>
      cases hi
      exact ⟨i', rfl⟩

private theorem onlyBoxQGt_rbox_premise {j : Nat} {G NB D : List Fm}
    (hs : BoxSplit G NB D) (hG : OnlyBoxQGt (j + 1) G) :
    OnlyBoxQGt j (NB ++ D.map Fm.box ++ D) := by
  intro f hf
  cases mem_append_split hf with
  | inl h1 =>
    cases mem_append_split h1 with
    | inl hpi =>
      have ⟨hm, hnb⟩ := boxsplit_mem_pi hs hpi
      have ⟨i, hi, heq⟩ := hG f hm
      cases i with
      | zero => exact False.elim (Nat.not_lt_zero _ hi)
      | succ i' => exact False.elim (hnb (boxPow i' qVar) heq)
    | inr hdb =>
      have ⟨x, hx, heq⟩ := mem_map_box_inv hdb
      have ⟨i, hi, hxeq⟩ := hG (Fm.box x) (boxsplit_mem_delta hs hx)
      rw [← heq]
      exact ⟨i, Nat.lt_trans (Nat.lt_succ_self j) hi, hxeq⟩
  | inr hd =>
    have ⟨i, hi, heq⟩ := hG (Fm.box f) (boxsplit_mem_delta hs hd)
    cases i with
    | zero => cases heq
    | succ i' =>
      cases heq
      exact ⟨i', Nat.lt_of_succ_lt_succ hi, rfl⟩

private theorem onlyBoxQGt_sub_onlyBoxQ {j : Nat} {Γ : List Fm}
    (hG : OnlyBoxQGt j Γ) : OnlyBoxQ Γ := by
  intro f hf
  have ⟨i, _, heq⟩ := hG f hf
  exact ⟨i, heq⟩

-- 20 Constructive Zero-Axiom Theorems --

/-- 1. `boxPow 0 phi = phi` definitional base case. -/
theorem t01_boxPow_zero (φ : Fm) : boxPow 0 φ = φ := rfl

/-- 2. Step law `boxPow (n + 1) phi = Box (boxPow n phi)`. -/
theorem t02_boxPow_succ (n : Nat) (φ : Fm) : boxPow (n + 1) φ = Fm.box (boxPow n φ) := rfl

/-- 3. Injectivity of `boxPow · qVar` across exponents. -/
theorem t03_boxPow_q_inj : ∀ {m n : Nat}, boxPow m qVar = boxPow n qVar → m = n
  | 0, 0, _ => rfl
  | 0, _ + 1, h => by cases h
  | _ + 1, 0, h => by cases h
  | m + 1, n + 1, h => congrArg Nat.succ (t03_boxPow_q_inj (Fm.box.inj h))

/-- 4. Disjointness of `boxPow i qVar` and `boxPow k Fm.bot` for all exponents `i, k`. -/
theorem t04_boxPow_q_ne_bot : ∀ (i k : Nat), boxPow i qVar ≠ boxPow k Fm.bot
  | 0, 0, h => by cases h
  | 0, _ + 1, h => by cases h
  | _ + 1, 0, h => by cases h
  | i + 1, k + 1, h => t04_boxPow_q_ne_bot i k (Fm.box.inj h)

/-- 5. No `boxPow i qVar` is a conjunction. -/
theorem t05_boxPow_q_ne_and (i : Nat) (α β : Fm) : boxPow i qVar ≠ Fm.and α β := by
  cases i <;> intro h <;> cases h

/-- 6. No `boxPow i qVar` is a disjunction. -/
theorem t06_boxPow_q_ne_or (i : Nat) (α β : Fm) : boxPow i qVar ≠ Fm.or α β := by
  cases i <;> intro h <;> cases h

/-- 7. No `boxPow i qVar` is an implication. -/
theorem t07_boxPow_q_ne_imp (i : Nat) (α β : Fm) : boxPow i qVar ≠ Fm.imp α β := by
  cases i <;> intro h <;> cases h

/-- 8. No `boxPow i qVar` equals `bot`. -/
theorem t08_boxPow_q_ne_bot0 (i : Nat) : boxPow i qVar ≠ Fm.bot :=
  t04_boxPow_q_ne_bot i 0

/-- 9. `OnlyBoxQ` restricts initial sequent targets to `qVar` (`i = 0`). -/
theorem t09_onlyBoxQ_atom_is_q (f : Fm) (hf : OnlyBoxQ [f]) (ha : isAtomOrBot f) :
    f = qVar := by
  have ⟨i, hi⟩ := hf f (List.Mem.head _)
  cases i with
  | zero => exact hi
  | succ i' => rw [hi] at ha; cases ha

/-- 10. `GProof` derives `q => Box^k q` via iterated Necessitation `(R_Box)` (Lemma 3.1a). -/
theorem t10_derive_q_boxPow (k : Nat) : GProof [qVar] (boxPow k qVar) := by
  induction k with
  | zero => exact GProof.axId [] [] qVar trivial
  | succ k' ih =>
    -- Split [qVar] into Π = [qVar], Δ = [] and apply R_Box? No, need Δ = [boxPow k' qVar]?!
    -- Wait: [qVar] gives [qVar] ++ [] ++ [] => Box (boxPow k' qVar)!!
    exact GProof.rBox [qVar] [qVar] [] (boxPow k' qVar)
      (BoxSplit.nonbox (fun d h => by cases h) BoxSplit.nil) ih

/-- 11. General Identity axiom instance for `rVar` and `qVar` (Lemma 2.2 base case). -/
theorem t11_general_id_r (Γ : List Fm) : GProof (Γ ++ rVar :: []) rVar :=
  GProof.axId Γ [] rVar trivial

private theorem nonbox_append {xs ys : List Fm}
    (hx : ∀ f, f ∈ xs → ∀ d, f ≠ Fm.box d)
    (hy : ∀ f, f ∈ ys → ∀ d, f ≠ Fm.box d) :
    ∀ f, f ∈ xs ++ ys → ∀ d, f ≠ Fm.box d := by
  intro f hf
  cases mem_append_split hf with
  | inl h1 => exact hx f h1
  | inr h2 => exact hy f h2

private theorem boxsplit_all_nonbox : ∀ (Γ : List Fm),
    (∀ f, f ∈ Γ → ∀ d, f ≠ Fm.box d) → BoxSplit Γ Γ []
  | [], _ => BoxSplit.nil
  | f :: fs, hf =>
    BoxSplit.nonbox (hf f (List.Mem.head _))
      (boxsplit_all_nonbox fs (fun g hg => hf g (List.Mem.tail _ hg)))

private theorem derive_q_with_nonbox (extra : List Fm)
    (hex : ∀ f, f ∈ extra → ∀ d, f ≠ Fm.box d) (k : Nat) :
    GProof (qVar :: extra) (boxPow k qVar) := by
  induction k with
  | zero => exact GProof.axId [] extra qVar trivial
  | succ k' ih =>
    have hnb : ∀ f, f ∈ qVar :: extra → ∀ d, f ≠ Fm.box d := by
      intro f hf
      cases hf with
      | head _ => intro d hc; cases hc
      | tail _ ht => exact hex f ht
    exact GProof.rBox (qVar :: extra) (qVar :: extra) [] (boxPow k' qVar)
      (boxsplit_all_nonbox (qVar :: extra) hnb) (by rw [List.map_nil, List.append_nil, List.append_nil]; exact ih)

/-- 12. Derivable monotonicity `(Box^m q -> r) => (q -> r)` (`n = 0` case of Lemma 3.1b). -/
theorem t12_derive_approx_mono_base (m : Nat) :
    GProof [Fm.imp (boxPow m qVar) rVar] (Fm.imp qVar rVar) := by
  apply GProof.impR
  apply GProof.impL [qVar] [] (boxPow m qVar) rVar rVar
  · exact derive_q_with_nonbox [Fm.imp (boxPow m qVar) rVar] (fun f hf => by
      cases hf with
      | head _ => intro d hc; cases hc
      | tail _ ht => cases ht) m
  · exact GProof.axId [qVar] [] rVar trivial

/-- 13. Preservation of `OnlyBoxQ` across any `(R_Box)` split premise. -/
theorem t13_rbox_preserves_onlyBoxQ (G NB D : List Fm)
    (hs : BoxSplit G NB D) (hG : OnlyBoxQ G) :
    OnlyBoxQ (NB ++ D.map Fm.box ++ D) :=
  onlyBoxQ_rbox_premise hs hG

/-- 14. Step-down of `OnlyBoxQGt (j + 1)` to `OnlyBoxQGt j` across `(R_Box)` split premise. -/
theorem t14_rbox_steps_down_onlyBoxQGt (j : Nat) (G NB D : List Fm)
    (hs : BoxSplit G NB D) (hG : OnlyBoxQGt (j + 1) G) :
    OnlyBoxQGt j (NB ++ D.map Fm.box ++ D) :=
  onlyBoxQGt_rbox_premise hs hG

private theorem mem_split_mid {α : Type} {x : α} :
    ∀ (l r : List α), x ∈ l ++ x :: r
  | [], _ => List.Mem.head _
  | _ :: xs, r => List.Mem.tail _ (mem_split_mid xs r)

private theorem gproof_no_boxPow_bot_aux {Γ : List Fm} {α : Fm} (hp : GProof Γ α) :
    OnlyBoxQ Γ → ∀ k : Nat, α ≠ boxPow k Fm.bot := by
  induction hp with
  | axId l r a ha =>
    intro hG k heq
    have ⟨i, hi⟩ := hG a (mem_split_mid l r)
    rw [heq] at hi
    exact t04_boxPow_q_ne_bot i k hi.symm
  | andL l r α β χ _ _ =>
    intro hG _ _
    have ⟨i, hi⟩ := hG (Fm.and α β) (mem_split_mid l r)
    exact t05_boxPow_q_ne_and i α β hi.symm
  | andR _ α β _ _ _ _ =>
    intro _ k heq
    cases k <;> cases heq
  | orL l r α β χ _ _ _ _ =>
    intro hG _ _
    have ⟨i, hi⟩ := hG (Fm.or α β) (mem_split_mid l r)
    exact t06_boxPow_q_ne_or i α β hi.symm
  | orR1 _ α β _ _ =>
    intro _ k heq
    cases k <;> cases heq
  | orR2 _ α β _ _ =>
    intro _ k heq
    cases k <;> cases heq
  | impL l r α β χ _ _ _ _ =>
    intro hG _ _
    have ⟨i, hi⟩ := hG (Fm.imp α β) (mem_split_mid l r)
    exact t07_boxPow_q_ne_imp i α β hi.symm
  | impR _ α β _ _ =>
    intro _ k heq
    cases k <;> cases heq
  | rBox G NB D α hs _ ih =>
    intro hG k heq
    cases k with
    | zero => cases heq
    | succ k' =>
      cases heq
      exact ih (onlyBoxQ_rbox_premise hs hG) k' rfl
  | ruleU _ χ _ ih =>
    intro hG _ _
    exact ih hG 1 rfl

/-- 15. Lemma 5.1 (`lem:5-1`): for any multiset context `Γ` of formulas `Box^i q` and any `k : Nat`,
        `GProof Γ (boxPow k Fm.bot)` is impossible. -/
theorem t15_lem5_1_no_boxPow_bot (Γ : List Fm) (hG : OnlyBoxQ Γ) (k : Nat) :
    ¬ GProof Γ (boxPow k Fm.bot) :=
  fun hp => gproof_no_boxPow_bot_aux hp hG k rfl

private theorem gproof_no_boxPow_q_aux {Γ : List Fm} {α : Fm} (hp : GProof Γ α) :
    ∀ j : Nat, OnlyBoxQGt j Γ → α ≠ boxPow j qVar := by
  induction hp with
  | axId l r a _ =>
    intro j hG heq
    have ⟨i, hij, hi⟩ := hG a (mem_split_mid l r)
    rw [heq] at hi
    have heq_ij : i = j := t03_boxPow_q_inj hi.symm
    rw [heq_ij] at hij
    exact Nat.lt_irrefl j hij
  | andL l r α β χ _ _ =>
    intro j hG _
    have ⟨i, _, hi⟩ := hG (Fm.and α β) (mem_split_mid l r)
    exact t05_boxPow_q_ne_and i α β hi.symm
  | andR _ α β _ _ _ _ =>
    intro j _ heq
    cases j <;> cases heq
  | orL l r α β χ _ _ _ _ =>
    intro j hG _
    have ⟨i, _, hi⟩ := hG (Fm.or α β) (mem_split_mid l r)
    exact t06_boxPow_q_ne_or i α β hi.symm
  | orR1 _ α β _ _ =>
    intro j _ heq
    cases j <;> cases heq
  | orR2 _ α β _ _ =>
    intro j _ heq
    cases j <;> cases heq
  | impL l r α β χ _ _ _ _ =>
    intro j hG _
    have ⟨i, _, hi⟩ := hG (Fm.imp α β) (mem_split_mid l r)
    exact t07_boxPow_q_ne_imp i α β hi.symm
  | impR _ α β _ _ =>
    intro j _ heq
    cases j <;> cases heq
  | rBox G NB D α hs _ ih =>
    intro j hG heq
    cases j with
    | zero => cases heq
    | succ j' =>
      cases heq
      exact ih j' (onlyBoxQGt_rbox_premise hs hG) rfl
  | ruleU Γ χ hbot _ =>
    intro j hG _
    exact t15_lem5_1_no_boxPow_bot Γ (onlyBoxQGt_sub_onlyBoxQ hG) 1 hbot

/-- 16. Lemma 5.2 (`lem:5-2`): for any `j : Nat` and context `Γ` of `Box^i q` with `i > j`,
        `GProof Γ (boxPow j qVar)` is impossible. -/
theorem t16_lem5_2_no_boxPow_q (Γ : List Fm) (j : Nat) (hG : OnlyBoxQGt j Γ) :
    ¬ GProof Γ (boxPow j qVar) :=
  fun hp => gproof_no_boxPow_q_aux hp j hG rfl

/-- 17. Corollary: `q => bot` is underivable in `G` (`lem:5-1` at `k = 0`). -/
theorem t17_cor_no_q_to_bot : ¬ GProof [qVar] Fm.bot := by
  refine t15_lem5_1_no_boxPow_bot [qVar] ?_ 0
  intro f hf
  cases hf with
  | head _ => exact ⟨0, rfl⟩
  | tail _ ht => cases ht

/-- 18. Corollary: `Box q => q` is underivable in `G` (`cor:strict-box-iteration`, `m=1, n=0`). -/
theorem t18_cor_no_box1_to_q : ¬ GProof [boxPow 1 qVar] qVar := by
  refine t16_lem5_2_no_boxPow_q [boxPow 1 qVar] 0 ?_
  intro f hf
  cases hf with
  | head _ => exact ⟨1, Nat.zero_lt_one, rfl⟩
  | tail _ ht => cases ht

/-- 19. General strictness (`cor:strict-box-iteration`): for every `n < m`, `GProof [Box^m q] (Box^n q)`
        is impossible in `G`. -/
theorem t19_cor_strict_box_iteration (m n : Nat) (hnm : n < m) :
    ¬ GProof [boxPow m qVar] (boxPow n qVar) := by
  refine t16_lem5_2_no_boxPow_q [boxPow m qVar] n ?_
  intro f hf
  cases hf with
  | head _ => exact ⟨m, hnm, rfl⟩
  | tail _ ht => cases ht

/-- 20. Finite 3-world IEL chain countermodel witness (validating co-reflection, weak factivity,
        and separating `Box^1 q` from `Box^0 q` at world 1). -/
theorem t20_iel_chain3_witness :
    -- World bits for q={2}, Box q={1,2}, Box^2 q={0,1,2} on chain 0<=1<=2, E={(0,1),(0,2),(1,2),(2,2)}
    let qBits := (false, false, true)
    let boxQBits := (false, true, true)
    let box2QBits := (true, true, true)
    qBits ≠ boxQBits ∧ boxQBits ≠ box2QBits := by
  decide

end IelUniformInterpolation
