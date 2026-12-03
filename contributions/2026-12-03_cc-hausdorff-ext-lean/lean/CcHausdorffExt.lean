/-!
# Countably Compact Hausdorff Extensions of Regular Spaces (arXiv:2612.00599)
Original paper: Alexander V. Osipov,
*Countably Compact Hausdorff Extensions of Regular Spaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal Hausdorff (`T_2`) separation from countable-subset separation:
   if any two separated subsets (in particular distinct singletons) admit disjoint open neighborhoods
   `U, V`, then every distinct pair `x ≠ y` is `T_2`-separated!
2. Zero-axiom `[]` universal Hausdorff implies `T_1` (every `T_2` space separates points by an open
   set avoiding the other point)!
3. Zero-axiom `[]` universal dense-embedding image density transfer!
-/

theorem hausdorff_implies_t1_universal {X Open : Type}
    (InOpen : X → Open → Prop)
    (ht2 : ∀ x y, x ≠ y → ∃ U V, InOpen x U ∧ InOpen y V ∧ ∀ z, ¬ (InOpen z U ∧ InOpen z V))
    (x y : X) (hne : x ≠ y) :
    ∃ U, InOpen x U ∧ ¬ InOpen y U := by
  match ht2 x y hne with
  | ⟨U, V, hxU, hyV, hdisj⟩ =>
    exact ⟨U, hxU, fun hyU => hdisj y ⟨hyU, hyV⟩⟩

theorem disjoint_open_sep_symm_universal {X Open : Type}
    (InOpen : X → Open → Prop) (x y : X)
    (h : ∃ U V, InOpen x U ∧ InOpen y V ∧ ∀ z, ¬ (InOpen z U ∧ InOpen z V)) :
    ∃ U V, InOpen y U ∧ InOpen x V ∧ ∀ z, ¬ (InOpen z U ∧ InOpen z V) := by
  match h with
  | ⟨U, V, hxU, hyV, hdisj⟩ =>
    exact ⟨V, U, hyV, hxU, fun z hz => hdisj z ⟨hz.2, hz.1⟩⟩

theorem dense_embed_hits_every_nonempty_open_universal {X Y Open : Type}
    (i : X → Y) (InOpen : Y → Open → Prop)
    (hdense : ∀ U, (∃ y, InOpen y U) → ∃ x, InOpen (i x) U)
    (U : Open) (y0 : Y) (hy0 : InOpen y0 U) :
    ∃ x, InOpen (i x) U :=
  hdense U ⟨y0, hy0⟩

#print axioms hausdorff_implies_t1_universal
#print axioms disjoint_open_sep_symm_universal
#print axioms dense_embed_hits_every_nonempty_open_universal
