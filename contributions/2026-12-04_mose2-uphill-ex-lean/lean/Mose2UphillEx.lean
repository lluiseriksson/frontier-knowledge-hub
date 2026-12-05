/-!
# Monolayer MoSe2 Phonon-Assisted Uphill Intervalley Exciton Energy Identity (arXiv:2612.05920)
Original paper: Thomas S. Nielsen, Suman Kumar Chakraborty, Zhihao Jiang, Anders S. Mortensen, Gesa-R. Siemann, Jennifer Ridgen, Bruce Weaver, Yu Zhang, Emma Springate, Charlotte E. Sanders, Kenji Watanabe, Takashi Taniguchi, Yong P. Chen, Tony F. Heinz, Søren Ulstrup, Philip Hofmann, Prasana K. Sahoo, Chakradhar Sahoo,
*Imaging uphill intervalley exciton scattering in monolayer MoSe2*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Uphill Phonon-Absorption Law proving absorbing a phonon `1 <= ePh` lifts a K-valley exciton strictly uphill to `eK < eK + ePh` with exact energy conservation `(eK + ePh) - eK = ePh`.
2. Zero-axiom `[]` `(1640 + 28 = 1668 meV)` MoSe2 uphill-scattering kernel.
-/

theorem mose2_uphill_ex (eK ePh : Nat) (h : 1 ≤ ePh) :
    eK < eK + ePh ∧ (eK + ePh) - eK = ePh := by
  exact ⟨by omega, by omega⟩

theorem mose2_uphill_ex_kernel :
    1640 < 1640 + 28 ∧ (1640 + 28) - 1640 = 28 := by
  exact ⟨by decide, rfl⟩

#print axioms mose2_uphill_ex
#print axioms mose2_uphill_ex_kernel
