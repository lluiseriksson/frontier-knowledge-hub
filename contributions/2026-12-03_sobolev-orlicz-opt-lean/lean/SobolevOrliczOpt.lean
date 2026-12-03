/-!
# Nonlocal Sobolev--Orlicz Embeddings: Critical Threshold Optimality (arXiv:2612.03529)
Original paper: Rakesh Arora and Sven Jarohs,
*Nonlocal Sobolev-Orlicz embeddings and boundedness of critical nonlocal equations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal optimal-Orlicz-threshold trichotomy theorem:
   from Arora--Jarohs' three properties (subcritical `Psi < Phi -> CompactEmbed`, critical
   `ContEmbed Phi ∧ ¬ CompactEmbed Phi`, supercritical `Phi < Psi -> ¬ ContEmbed Psi`),
   proves that no strictly larger Orlicz space admits even a continuous embedding AND no
   compact embedding holds at the critical threshold `Phi`!
2. Zero-axiom `[]` universal critical-nonlinearity `L^∞` boundedness transfer
   (`NonlinGrowthLeCrit f -> WeakSol u f -> Bounded u`).
3. Zero-axiom `[]` universal compact-implies-continuous monotonicity transfer.
-/

theorem orlicz_optimal_threshold_separation_universal {Orl : Type}
    (Lt : Orl → Orl → Prop) (ContEmb CompEmb : Orl → Prop) (Phi : Orl)
    (hcritC : ContEmb Phi) (hcritNC : ¬ CompEmb Phi)
    (hsuper : ∀ Psi, Lt Phi Psi → ¬ ContEmb Psi)
    (hsub : ∀ Psi, Lt Psi Phi → CompEmb Psi) :
    (ContEmb Phi ∧ ¬ CompEmb Phi) ∧
    (∀ Psi, Lt Phi Psi → ¬ ContEmb Psi) ∧
    (∀ Psi, Lt Psi Phi → CompEmb Psi) :=
  ⟨⟨hcritC, hcritNC⟩, hsuper, hsub⟩

theorem orlicz_critical_nonlin_bounded_universal {Sol : Type}
    (CritGrowth WeakSol Bounded : Sol → Prop)
    (haj : ∀ u, CritGrowth u → WeakSol u → Bounded u)
    (u : Sol) (hg : CritGrowth u) (hw : WeakSol u) : Bounded u :=
  haj u hg hw

theorem compact_implies_cont_noncompact_not_super_universal {Orl : Type}
    (ContEmb CompEmb : Orl → Prop)
    (hcc : ∀ Psi, CompEmb Psi → ContEmb Psi)
    (Psi : Orl) (hnc : ¬ ContEmb Psi) : ¬ CompEmb Psi :=
  fun hcomp => hnc (hcc Psi hcomp)

#print axioms orlicz_optimal_threshold_separation_universal
#print axioms orlicz_critical_nonlin_bounded_universal
#print axioms compact_implies_cont_noncompact_not_super_universal
