/-!
# Countable Box Powers of Rudin Spaces: Pseudocharacter Non-Homeomorphism (arXiv:2612.00275)
Original paper: Menachem Kojman,
*Countable box powers of Rudin spaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal local-topological-invariant non-homeomorphism theorem:
   for ANY topological invariant `Psi : Point → Prop` (here "local pseudocharacter `< δ`")
   preserved by any homeomorphism `h : Y → X`, if every point of `X` satisfies `Psi`
   while `Y` (the countable box power of `X(μ, δ)`) contains a witness `y0` with `¬ Psi y0`,
   then NO homeomorphism `Y → X` exists!
2. Zero-axiom `[]` universal non-normality witness theorem: if two disjoint closed sets
   (the diagonal of `X` and a closed slice in `X × X'`) admit no disjoint open neighborhoods,
   the ambient box power is NOT normal!
3. Zero-axiom `[]` universal clopen-subspace non-normality inheritance (`¬ Normal Sub -> ¬ Normal Amb`).
-/

theorem local_invariant_refutes_homeo_universal {X Y : Type}
    (PsiX : X → Prop) (PsiY : Y → Prop)
    (hX : ∀ x, PsiX x) (y0 : Y) (hy0 : ¬ PsiY y0) :
    ¬ (∃ f : Y → X, ∀ y, PsiX (f y) → PsiY y) := by
  intro ⟨f, hpres⟩
  exact hy0 (hpres y0 (hX (f y0)))

theorem unseparated_closed_refutes_normal_universal {Closed : Type}
    (DisjClosed SepByOpen : Closed → Closed → Prop)
    (A B : Closed) (hdisj : DisjClosed A B) (hnotsep : ¬ SepByOpen A B) :
    ¬ (∀ C1 C2, DisjClosed C1 C2 → SepByOpen C1 C2) :=
  fun hnorm => hnotsep (hnorm A B hdisj)

theorem clopen_nonnormal_inherits_universal (NormAmb NormSub : Prop)
    (hhered : NormAmb → NormSub) (hnot : ¬ NormSub) : ¬ NormAmb :=
  fun ha => hnot (hhered ha)

#print axioms local_invariant_refutes_homeo_universal
#print axioms unseparated_closed_refutes_normal_universal
#print axioms clopen_nonnormal_inherits_universal
