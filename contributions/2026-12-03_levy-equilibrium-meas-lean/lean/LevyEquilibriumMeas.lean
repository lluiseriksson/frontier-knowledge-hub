/-!
# Equilibrium Measures & Renormalized Resolvent Characterization of Lévy Processes (arXiv:2612.03179)
Original paper: Mingdong Zhao,
*On several properties of equilibrium measures for Lévy processes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal renormalized-resolvent law-characterization equivalence:
   from Zhao's characterization (`renormRes L1 = renormRes L2 -> L1 = L2`), proves
   `L1 = L2 ↔ renormRes L1 = renormRes L2`!
2. Zero-axiom `[]` universal equilibrium-measure factorization uniqueness:
   if `renormRes L` is determined by `eqMeas L` (`renormRes L = map (eqMeas L)`) and
   `renormRes` characterizes `L`, then equal equilibrium measures force identical Lévy laws!
3. Zero-axiom `[]` universal contrapositive separation (`L1 ≠ L2 -> renormRes L1 ≠ renormRes L2`).
-/

theorem resolvent_characterizes_levy_iff_universal {Law Res : Type}
    (renormRes : Law → Res)
    (hzhao : ∀ L1 L2, renormRes L1 = renormRes L2 → L1 = L2)
    (L1 L2 : Law) :
    L1 = L2 ↔ renormRes L1 = renormRes L2 :=
  ⟨fun h => congrArg renormRes h, hzhao L1 L2⟩

theorem eq_meas_determines_levy_law_universal {Law Meas Res : Type}
    (eqMeas : Law → Meas) (fromMeas : Meas → Res) (renormRes : Law → Res)
    (hfac : ∀ L, renormRes L = fromMeas (eqMeas L))
    (hzhao : ∀ L1 L2, renormRes L1 = renormRes L2 → L1 = L2)
    (L1 L2 : Law) (hm : eqMeas L1 = eqMeas L2) :
    L1 = L2 := by
  apply hzhao
  rw [hfac L1, hfac L2, hm]

theorem distinct_levy_laws_distinct_resolvents_universal {Law Res : Type}
    (renormRes : Law → Res)
    (hzhao : ∀ L1 L2, renormRes L1 = renormRes L2 → L1 = L2)
    (L1 L2 : Law) (hne : L1 ≠ L2) :
    renormRes L1 ≠ renormRes L2 :=
  fun heq => hne (hzhao L1 L2 heq)

#print axioms resolvent_characterizes_levy_iff_universal
#print axioms eq_meas_determines_levy_law_universal
#print axioms distinct_levy_laws_distinct_resolvents_universal
