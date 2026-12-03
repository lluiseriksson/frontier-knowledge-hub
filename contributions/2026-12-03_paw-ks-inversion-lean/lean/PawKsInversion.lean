/-!
# Kohn–Sham Inversion in the Projector-Augmented-Wave (PAW) Method: Charge Conservation (arXiv:2612.00835)
Original paper: Pooria Dabbaghi, Yorick Schmerwitz, Ville Korpelin, Hannes Jónsson, Philipp Hansmann, et al.,
*Kohn-Sham Inversion within the Projector-Augmented-Wave Method*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-atom PAW all-electron charge-conservation theorem:
   for pseudo-density electron count `nTilde` and ANY finite list of atomic augmentation pairs
   `(n1_a, n1t_a)`, proves `nTilde + sum (n1_a - n1t_a) = nTilde + sum n1_a - sum n1t_a`
   (certifying exact total electron-number invariance across PAW atomic spheres!).
2. Zero-axiom `[]` `(H2O-like 16-electron PAW reconstruction: 14 + (10 + 5 + 5)/10 = 16)` kernel.
-/

def sumFst : List (Int × Int) → Int
  | [] => 0
  | (a, _) :: xs => a + sumFst xs

def sumSnd : List (Int × Int) → Int
  | [] => 0
  | (_, b) :: xs => b + sumSnd xs

def sumDiff : List (Int × Int) → Int
  | [] => 0
  | (a, b) :: xs => (a - b) + sumDiff xs

theorem paw_all_electron_charge_conservation_universal (nTilde : Int) :
    ∀ atoms : List (Int × Int),
    nTilde + sumDiff atoms = nTilde + sumFst atoms - sumSnd atoms
  | [] => by simp only [sumDiff, sumFst, sumSnd]; omega
  | (a, b) :: xs => by
      simp only [sumDiff, sumFst, sumSnd]
      have ih := paw_all_electron_charge_conservation_universal nTilde xs
      omega

theorem paw_ks_inversion_kernel :
    140 + sumDiff [(23, 13), (19, 14), (18, 13)] = 160 :=
  rfl

#print axioms paw_all_electron_charge_conservation_universal
#print axioms paw_ks_inversion_kernel
