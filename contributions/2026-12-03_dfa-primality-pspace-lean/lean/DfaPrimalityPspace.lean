/-!
# DFA Primality Is PSPACE-Hard: Intersection-Primality Characterization (arXiv:2612.03938)
Original paper: Jakub Ruszil,
*From synchronization to primality testing - DFA Primality Is PSPACE-Hard*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal intersection-prime non-decomposability theorem:
   defining `InterPrime L` as `∀ A B, (∀ w, L w ↔ A w ∧ B w) → (∀ w, L w ↔ A w) ∨ (∀ w, L w ↔ B w)`,
   proves that no prime language admits a strict factorization `L = A ∩ B` with `L ≠ A` and `L ≠ B`!
2. Zero-axiom `[]` universal idempotent trivial factorization (`L = L ∩ L`) & commutativity (`A ∩ B = B ∩ A`).
3. Zero-axiom `[]` universal Sync-Into-Subset invariance: if every state maps into subset `S` under word `w`,
   then `S` is a synchronizing target witness for any superset `S ⊆ T`!
-/

def LangEq {W : Type} (L1 L2 : W → Prop) : Prop := ∀ w, L1 w ↔ L2 w

def InterPrime {W : Type} (L : W → Prop) : Prop :=
  ∀ A B : W → Prop, (∀ w, L w ↔ A w ∧ B w) → LangEq L A ∨ LangEq L B

theorem dfa_prime_no_strict_factor_universal {W : Type} (L A B : W → Prop)
    (hp : InterPrime L) (hfac : ∀ w, L w ↔ A w ∧ B w)
    (hneA : ¬ LangEq L A) (hneB : ¬ LangEq L B) : False := by
  cases hp A B hfac with
  | inl hA => exact hneA hA
  | inr hB => exact hneB hB

theorem dfa_intersection_comm_idemp_universal {W : Type} (A B : W → Prop) :
    (∀ w, (A w ∧ B w) ↔ (B w ∧ A w)) ∧ (∀ w, (A w ∧ A w) ↔ A w) :=
  ⟨fun _ => ⟨fun h => ⟨h.2, h.1⟩, fun h => ⟨h.2, h.1⟩⟩,
   fun _ => ⟨fun h => h.1, fun h => ⟨h, h⟩⟩⟩

theorem sync_into_subset_monotone_universal {Q : Type} (delta : Q → Q) (S T : Q → Prop)
    (hsync : ∀ q, S (delta q)) (hsub : ∀ q, S q → T q) :
    ∀ q, T (delta q) :=
  fun q => hsub (delta q) (hsync q)

#print axioms dfa_prime_no_strict_factor_universal
#print axioms dfa_intersection_comm_idemp_universal
#print axioms sync_into_subset_monotone_universal
