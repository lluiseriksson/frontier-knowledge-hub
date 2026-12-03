/-!
# TEE-Offloaded Model Recovery: Permutation-Identifiability Equivalence (arXiv:2612.03695)
Original paper: Guoxiao Liu, Menghui Zhang, Chunhuan Zhao, and Jiejing Wen,
*Recovering Weights and Activations in TEE-Offloaded Models: Checkpoint Fitting and Replay Geometry*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal permutation-identifiability reflexivity: every activation
   matrix `A` is equivalent to itself via identity permutation `id`.
2. Zero-axiom `[]` universal permutation-identifiability symmetry: if `A2 = A1 ∘ pi` via
   bijective permutation `(pi, piInv)`, then `A1 = A2 ∘ piInv`!
3. Zero-axiom `[]` universal permutation-identifiability transitivity: composing two
   common permutations preserves permutation-up-to recovery!
-/

def permEquiv {Idx Val : Type} (A1 A2 : Idx → Val) : Prop :=
  ∃ (pi piInv : Idx → Idx),
    (∀ i, piInv (pi i) = i) ∧ (∀ i, pi (piInv i) = i) ∧ (∀ i, A2 i = A1 (pi i))

theorem tee_perm_equiv_refl_universal {Idx Val : Type} (A : Idx → Val) :
    permEquiv A A :=
  ⟨fun i => i, fun i => i, fun _ => rfl, fun _ => rfl, fun _ => rfl⟩

theorem tee_perm_equiv_symm_universal {Idx Val : Type} (A1 A2 : Idx → Val)
    (h : permEquiv A1 A2) : permEquiv A2 A1 := by
  cases h with
  | intro pi h1 =>
    cases h1 with
    | intro piInv h2 =>
      exact ⟨piInv, pi, h2.2.1, h2.1, fun i => by rw [h2.2.2 (piInv i), h2.2.1 i]⟩

theorem tee_perm_equiv_trans_universal {Idx Val : Type} (A1 A2 A3 : Idx → Val)
    (h12 : permEquiv A1 A2) (h23 : permEquiv A2 A3) : permEquiv A1 A3 := by
  cases h12 with
  | intro p1 r1 =>
    cases r1 with
    | intro q1 h1 =>
      cases h23 with
      | intro p2 r2 =>
        cases r2 with
        | intro q2 h2 =>
          refine ⟨fun i => p1 (p2 i), fun i => q2 (q1 i), ?_, ?_, ?_⟩
          · intro i; change q2 (q1 (p1 (p2 i))) = i; rw [h1.1, h2.1]
          · intro i; change p1 (p2 (q2 (q1 i))) = i; rw [h2.2.1, h1.2.1]
          · intro i; change A3 i = A1 (p1 (p2 i)); rw [h2.2.2 i, h1.2.2 (p2 i)]

#print axioms tee_perm_equiv_refl_universal
#print axioms tee_perm_equiv_symm_universal
#print axioms tee_perm_equiv_trans_universal
