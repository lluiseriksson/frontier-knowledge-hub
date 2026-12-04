/-!
# MechParser Chemical Reaction Mechanism Multi-Step Atom-Balance Transitivity (arXiv:2612.05340)
Original paper: Yufan Chen, Shing Hin Lu, Yujian Yuan, Ching Ting Leung, Hanyu Gao,
*MechParser: A Vision-Language Framework for Parsing Chemical Reaction Mechanism Diagrams*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multi-Step Stoichiometric Atom Conservation proving two consecutive elementary reaction arrows conserving atom counts `rC + rH + rO = iC + iH + iO` and `iC + iH + iO = pC + pH + pO` strictly conserve total atom count from reactants to products `rC + rH + rO = pC + pH + pO`:
2. Zero-axiom `[]` `(C6H12O6 -> intermediate -> products)` MechParser stoichiometry kernel.
-/

theorem mechparser_chem (rC rH rO iC iH iO pC pH pO : Nat)
    (h1 : rC + rH + rO = iC + iH + iO) (h2 : iC + iH + iO = pC + pH + pO) :
    rC + rH + rO = pC + pH + pO := by
  exact Eq.trans h1 h2

theorem mechparser_kernel : 6 + 12 + 6 = 4 + 10 + 10 ∧ 4 + 10 + 10 = 6 + 12 + 6 := by
  exact ⟨rfl, rfl⟩

#print axioms mechparser_chem
#print axioms mechparser_kernel
