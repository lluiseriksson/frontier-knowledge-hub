/-
Deep-embedded, zero-dependency, 0-Classical.choice formalization of STILL's
delayed linear context partitioning, resource hiding, multiplicative disjointness
(Lemma lem:mech_disjoint), kernel derivability, and linearity rejection (arXiv:2612.04693).
-/

inductive ILLTy where
  | atom : Nat → ILLTy
  | one : ILLTy
  | tensor : ILLTy → ILLTy → ILLTy
  | lolli : ILLTy → ILLTy → ILLTy
  | withTy : ILLTy → ILLTy → ILLTy
  deriving DecidableEq

abbrev Ctx := List (Nat × ILLTy)

def memNat (x : Nat) : List Nat → Bool
  | [] => false
  | y :: ys => if x == y then true else memNat x ys

def removeNat (x : Nat) : List Nat → List Nat
  | [] => []
  | y :: ys => if x == y then removeNat x ys else y :: removeNat x ys

def lookupCtx (x : Nat) : Ctx → Option ILLTy
  | [] => none
  | (k, A) :: rest => if x == k then some A else lookupCtx x rest

def hideCtx (hidden : List Nat) : Ctx → Ctx
  | [] => []
  | (k, A) :: rest =>
    if memNat k hidden then hideCtx hidden rest else (k, A) :: hideCtx hidden rest

def ctxKeys : Ctx → List Nat
  | [] => []
  | (k, _) :: rest => k :: ctxKeys rest

inductive SubTree where
  | idLeaf : Nat → ILLTy → SubTree
  | oneLeaf : SubTree
  | tensorNode : SubTree → SubTree → ILLTy → ILLTy → SubTree
  | withNode : SubTree → SubTree → ILLTy → ILLTy → SubTree
  | lolliNode : Nat → ILLTy → ILLTy → SubTree → SubTree

def treeGoal : SubTree → ILLTy
  | .idLeaf _ A => A
  | .oneLeaf => .one
  | .tensorNode _ _ A B => .tensor A B
  | .withNode _ _ A B => .withTy A B
  | .lolliNode _ A B _ => .lolli A B

def resList : SubTree → List Nat
  | .idLeaf k _ => [k]
  | .oneLeaf => []
  | .tensorNode t1 t2 _ _ => resList t1 ++ resList t2
  | .withNode t1 t2 _ _ => resList t1 ++ resList t2
  | .lolliNode x _ _ t => removeNat x (resList t)

inductive WfTree : Ctx → SubTree → Prop where
  | id (Δ : Ctx) (k : Nat) (A : ILLTy) :
      lookupCtx k Δ = some A → WfTree Δ (.idLeaf k A)
  | one (Δ : Ctx) : WfTree Δ .oneLeaf
  | tensor (Δ : Ctx) (t1 t2 : SubTree) (A B : ILLTy) :
      treeGoal t1 = A →
      treeGoal t2 = B →
      WfTree (hideCtx (resList t2) Δ) t1 →
      WfTree (hideCtx (resList t1) Δ) t2 →
      WfTree Δ (.tensorNode t1 t2 A B)
  | withR (Δ : Ctx) (t1 t2 : SubTree) (A B : ILLTy) :
      treeGoal t1 = A →
      treeGoal t2 = B →
      WfTree Δ t1 →
      WfTree Δ t2 →
      WfTree Δ (.withNode t1 t2 A B)
  | lolliR (Δ : Ctx) (x : Nat) (A B : ILLTy) (t : SubTree) :
      lookupCtx x Δ = none →
      memNat x (resList t) = true →
      treeGoal t = B →
      WfTree ((x, A) :: Δ) t →
      WfTree Δ (.lolliNode x A B t)

inductive ILLDerivable : Ctx → ILLTy → Prop where
  | id (k : Nat) (A : ILLTy) :
      ILLDerivable [(k, A)] A
  | oneR : ILLDerivable [] .one
  | tensorR (Δ1 Δ2 Δ : Ctx) (A B : ILLTy) :
      (∀ x, x ∈ ctxKeys Δ1 → x ∈ ctxKeys Δ2 → False) →
      (∀ x A0, lookupCtx x Δ = some A0 ↔
        (lookupCtx x Δ1 = some A0 ∨ lookupCtx x Δ2 = some A0)) →
      ILLDerivable Δ1 A →
      ILLDerivable Δ2 B →
      ILLDerivable Δ (.tensor A B)
  | withR (Δ : Ctx) (A B : ILLTy) :
      ILLDerivable Δ A →
      ILLDerivable Δ B →
      ILLDerivable Δ (.withTy A B)
  | lolliR (Δ : Ctx) (x : Nat) (A B : ILLTy) :
      lookupCtx x Δ = none →
      ILLDerivable ((x, A) :: Δ) B →
      ILLDerivable Δ (.lolli A B)

theorem T1_memNat_append (x : Nat) (xs ys : List Nat) :
    memNat x (xs ++ ys) = (memNat x xs || memNat x ys) := by
  induction xs with
  | nil => rfl
  | cons z zs ih =>
    change (if x == z then true else memNat x (zs ++ ys)) =
      ((if x == z then true else memNat x zs) || memNat x ys)
    cases hxz : (x == z)
    · simp [ih]
    · simp

theorem T2_memNat_remove_self (x : Nat) (xs : List Nat) :
    memNat x (removeNat x xs) = false := by
  induction xs with
  | nil => rfl
  | cons y ys ih =>
    change memNat x (if x == y then removeNat x ys else y :: removeNat x ys) = false
    cases hxy : (x == y)
    · simp [memNat, hxy, ih]
    · simp [ih]

theorem T3_memNat_remove_ne (x y : Nat) (xs : List Nat) (hxy : (x == y) = false) :
    memNat x (removeNat y xs) = memNat x xs := by
  induction xs with
  | nil => rfl
  | cons z zs ih =>
    change memNat x (if y == z then removeNat y zs else z :: removeNat y zs) =
      (if x == z then true else memNat x zs)
    cases hyz : (y == z)
    · cases hxz : (x == z)
      · simp [memNat, hxz, ih]
      · simp [memNat, hxz]
    · have hyeqz : y = z := Nat.eq_of_beq_eq_true hyz
      subst hyeqz
      simp [hxy, ih]

theorem T4_memNat_remove_implies_mem (x y : Nat) (xs : List Nat)
    (hm : memNat x (removeNat y xs) = true) :
    memNat x xs = true := by
  cases hxy : (x == y)
  · rw [← T3_memNat_remove_ne x y xs hxy]
    exact hm
  · have heq : x = y := Nat.eq_of_beq_eq_true hxy
    subst heq
    rw [T2_memNat_remove_self] at hm
    contradiction

theorem T5_lookup_hideCtx_none_of_mem (x : Nat) (hidden : List Nat) (Δ : Ctx)
    (hm : memNat x hidden = true) :
    lookupCtx x (hideCtx hidden Δ) = none := by
  induction Δ with
  | nil => rfl
  | cons p rest ih =>
    rcases p with ⟨k, A⟩
    change lookupCtx x (if memNat k hidden then hideCtx hidden rest else (k, A) :: hideCtx hidden rest) = none
    cases hkh : memNat k hidden
    · simp only [Bool.false_eq_true, ↓reduceIte, lookupCtx]
      cases hxk : (x == k)
      · simp [ih]
      · have heq : x = k := Nat.eq_of_beq_eq_true hxk
        subst heq
        rw [hm] at hkh
        contradiction
    · simp [ih]

theorem T6_lookup_hideCtx_some_implies_orig (x : Nat) (hidden : List Nat) (Δ : Ctx) (A : ILLTy)
    (hl : lookupCtx x (hideCtx hidden Δ) = some A) :
    lookupCtx x Δ = some A ∧ memNat x hidden = false := by
  have hnot : memNat x hidden = false := by
    cases hm : memNat x hidden
    · rfl
    · have hnone := T5_lookup_hideCtx_none_of_mem x hidden Δ hm
      rw [hnone] at hl
      contradiction
  induction Δ with
  | nil => contradiction
  | cons p rest ih =>
    rcases p with ⟨k, B⟩
    change lookupCtx x (if memNat k hidden then hideCtx hidden rest else (k, B) :: hideCtx hidden rest) = some A at hl
    cases hkh : memNat k hidden
    · rw [hkh] at hl
      change lookupCtx x ((k, B) :: hideCtx hidden rest) = some A at hl
      change (if x == k then some B else lookupCtx x (hideCtx hidden rest)) = some A at hl
      cases hxk : (x == k)
      · rw [hxk] at hl
        change lookupCtx x (hideCtx hidden rest) = some A at hl
        change (if x == k then some B else lookupCtx x rest) = some A ∧ memNat x hidden = false
        rw [hxk]
        exact ⟨(ih hl).1, hnot⟩
      · rw [hxk] at hl
        change (if x == k then some B else lookupCtx x rest) = some A ∧ memNat x hidden = false
        rw [hxk]
        exact ⟨hl, hnot⟩
    · rw [hkh] at hl
      change lookupCtx x (hideCtx hidden rest) = some A at hl
      have ⟨hr, _⟩ := ih hl
      have hxk : (x == k) = false := by
        cases hc : (x == k)
        · rfl
        · have heq : x = k := Nat.eq_of_beq_eq_true hc
          subst heq
          rw [hnot] at hkh
          contradiction
      change (if x == k then some B else lookupCtx x rest) = some A ∧ memNat x hidden = false
      rw [hxk]
      exact ⟨hr, hnot⟩

theorem T7_wf_res_lookup_some (Δ : Ctx) (t : SubTree) (x : Nat)
    (hwf : WfTree Δ t) (hx : memNat x (resList t) = true) :
    ∃ A, lookupCtx x Δ = some A := by
  induction hwf generalizing x with
  | id Δ' k A hlk =>
    change memNat x [k] = true at hx
    have hxk : (x == k) = true := by
      cases hc : (x == k) <;> simp [memNat, hc] at hx
      rfl
    have heq : x = k := Nat.eq_of_beq_eq_true hxk
    subst heq
    exact ⟨A, hlk⟩
  | one Δ' =>
    contradiction
  | tensor Δ' t1 t2 _ _ _ _ _ _ ih1 ih2 =>
    change memNat x (resList t1 ++ resList t2) = true at hx
    rw [T1_memNat_append] at hx
    cases h1 : memNat x (resList t1)
    · simp only [h1, Bool.false_or] at hx
      obtain ⟨A, hl⟩ := ih2 x hx
      exact ⟨A, (T6_lookup_hideCtx_some_implies_orig x (resList t1) Δ' A hl).1⟩
    · obtain ⟨A, hl⟩ := ih1 x h1
      exact ⟨A, (T6_lookup_hideCtx_some_implies_orig x (resList t2) Δ' A hl).1⟩
  | withR Δ' t1 t2 _ _ _ _ _ _ ih1 ih2 =>
    change memNat x (resList t1 ++ resList t2) = true at hx
    rw [T1_memNat_append] at hx
    cases h1 : memNat x (resList t1)
    · simp only [h1, Bool.false_or] at hx
      exact ih2 x hx
    · exact ih1 x h1
  | lolliR Δ' y A B t' hnone _ _ _ ih =>
    change memNat x (removeNat y (resList t')) = true at hx
    have hne : (x == y) = false := by
      cases hxy : (x == y)
      · rfl
      · have heq : x = y := Nat.eq_of_beq_eq_true hxy
        subst heq
        rw [T2_memNat_remove_self] at hx
        contradiction
    have hxt := T4_memNat_remove_implies_mem x y (resList t') hx
    obtain ⟨A0, hl⟩ := ih x hxt
    change (if x == y then some A else lookupCtx x Δ') = some A0 at hl
    simp [hne] at hl
    exact ⟨A0, hl⟩

theorem T8_multiplicative_disjoint (Δ : Ctx) (t1 t2 : SubTree) (A B : ILLTy) (x : Nat)
    (hwf : WfTree Δ (.tensorNode t1 t2 A B)) (hx : memNat x (resList t1) = true) :
    memNat x (resList t2) = false := by
  cases hwf with
  | tensor _ _ _ _ _ _ _ hwf1 _ =>
    obtain ⟨A0, hl⟩ := T7_wf_res_lookup_some (hideCtx (resList t2) Δ) t1 x hwf1 hx
    exact (T6_lookup_hideCtx_some_implies_orig x (resList t2) Δ A0 hl).2

theorem T9_multiplicative_disjoint_symm (Δ : Ctx) (t1 t2 : SubTree) (A B : ILLTy) (x : Nat)
    (hwf : WfTree Δ (.tensorNode t1 t2 A B)) (hx : memNat x (resList t2) = true) :
    memNat x (resList t1) = false := by
  cases hwf with
  | tensor _ _ _ _ _ _ _ _ hwf2 =>
    obtain ⟨A0, hl⟩ := T7_wf_res_lookup_some (hideCtx (resList t1) Δ) t2 x hwf2 hx
    exact (T6_lookup_hideCtx_some_implies_orig x (resList t1) Δ A0 hl).2

theorem T10_linearity_p_lolli_one_rejected (A : ILLTy) :
    ¬ WfTree [] (.lolliNode 0 A .one .oneLeaf) := by
  intro hwf
  cases hwf with
  | lolliR _ _ _ _ _ _ hmem _ _ =>
    contradiction

theorem T11_multiplicative_collision_rejected (k : Nat) (A : ILLTy) (Δ : Ctx) :
    ¬ WfTree Δ (.tensorNode (.idLeaf k A) (.idLeaf k A) A A) := by
  intro hwf
  have hk : (k == k) = true := by
    clear hwf
    induction k with
    | zero => rfl
    | succ _ ih => exact ih
  have hm : memNat k (resList (.idLeaf k A)) = true := by
    change (if k == k then true else false) = true
    rw [hk]
    rfl
  have hf := T8_multiplicative_disjoint Δ (.idLeaf k A) (.idLeaf k A) A A k hwf hm
  rw [hm] at hf
  cases hf

theorem T12_swap_example_wf (A B : ILLTy) :
    WfTree [(0, A), (1, B)] (.tensorNode (.idLeaf 1 B) (.idLeaf 0 A) B A) := by
  apply WfTree.tensor _ _ _ B A rfl rfl
  · apply WfTree.id
    rfl
  · apply WfTree.id
    rfl

theorem T13_bookkeep_example_wf (A : ILLTy) :
    WfTree [] (.lolliNode 0 A A (.idLeaf 0 A)) := by
  exact WfTree.lolliR [] 0 A A (.idLeaf 0 A) rfl rfl rfl (WfTree.id [(0, A)] 0 A rfl)

theorem T14_additive_reuse_wf (A B : ILLTy) :
    WfTree [(0, A), (1, B)]
      (.withNode
        (.tensorNode (.idLeaf 0 A) (.idLeaf 1 B) A B)
        (.tensorNode (.idLeaf 0 A) (.idLeaf 1 B) A B)
        (.tensor A B) (.tensor A B)) := by
  apply WfTree.withR _ _ _ (.tensor A B) (.tensor A B) rfl rfl
  · exact WfTree.tensor _ _ _ A B rfl rfl (WfTree.id _ 0 A rfl) (WfTree.id _ 1 B rfl)
  · exact WfTree.tensor _ _ _ A B rfl rfl (WfTree.id _ 0 A rfl) (WfTree.id _ 1 B rfl)

theorem T15_kernel_tensor_swap (A B : ILLTy) :
    ILLDerivable [(0, A), (1, B)] (.tensor B A) := by
  apply ILLDerivable.tensorR [(1, B)] [(0, A)] [(0, A), (1, B)] B A
  · intro x h1 h2
    cases h1 with
    | head =>
      cases h2 with
      | tail _ ht => cases ht
    | tail _ h1t => cases h1t
  · intro x A0
    cases x with
    | zero =>
      exact Iff.intro
        (fun h => Or.inr h)
        (fun h => by
          cases h with
          | inl h1 => cases h1
          | inr h2 => exact h2)
    | succ m =>
      cases m with
      | zero =>
        exact Iff.intro
          (fun h => Or.inl h)
          (fun h => by
            cases h with
            | inl h1 => exact h1
            | inr h2 => cases h2)
      | succ k =>
        exact Iff.intro
          (fun h => by cases h)
          (fun h => by
            cases h with
            | inl h1 => cases h1
            | inr h2 => cases h2)
  · exact ILLDerivable.id 1 B
  · exact ILLDerivable.id 0 A

theorem T16_kernel_identity_lolli (A : ILLTy) :
    ILLDerivable [] (.lolli A A) :=
  ILLDerivable.lolliR [] 0 A A rfl (ILLDerivable.id 0 A)

theorem T17_kernel_linearity_counterexample (p : Nat) :
    ¬ ILLDerivable [] (.lolli (.atom p) .one) := by
  intro h
  cases h with
  | lolliR _ _ _ _ _ hsub =>
    cases hsub

theorem T18_hideCtx_shrinking (x : Nat) (hidden : List Nat) (Δ : Ctx) (A : ILLTy)
    (hl : lookupCtx x (hideCtx hidden Δ) = some A) :
    lookupCtx x Δ = some A :=
  (T6_lookup_hideCtx_some_implies_orig x hidden Δ A hl).1

theorem T19_hideCtx_empty_noop (Δ : Ctx) :
    hideCtx [] Δ = Δ := by
  induction Δ with
  | nil => rfl
  | cons p rest ih =>
    rcases p with ⟨k, A⟩
    change (if memNat k [] then hideCtx [] rest else (k, A) :: hideCtx [] rest) = (k, A) :: rest
    rw [ih]
    rfl

theorem T20_hideCtx_append_compose (xs ys : List Nat) (Δ : Ctx) :
    hideCtx (xs ++ ys) Δ = hideCtx ys (hideCtx xs Δ) := by
  induction Δ with
  | nil => rfl
  | cons p rest ih =>
    rcases p with ⟨k, A⟩
    change (if memNat k (xs ++ ys) then hideCtx (xs ++ ys) rest else (k, A) :: hideCtx (xs ++ ys) rest) =
      hideCtx ys (if memNat k xs then hideCtx xs rest else (k, A) :: hideCtx xs rest)
    rw [T1_memNat_append, ih]
    cases hx : memNat k xs
    · simp only [Bool.false_or, ↓reduceIte, Bool.false_eq_true]
      change (if memNat k ys then hideCtx ys (hideCtx xs rest) else (k, A) :: hideCtx ys (hideCtx xs rest)) =
        hideCtx ys ((k, A) :: hideCtx xs rest)
      rfl
    · simp only [Bool.true_or, ↓reduceIte]
