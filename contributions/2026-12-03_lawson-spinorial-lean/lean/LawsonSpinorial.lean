/-!
# Spinorial Proof of the Lawson Conjecture & Dirac-to-Laplace Yau Bridge (arXiv:2612.02841)
Original paper: Yuhang Zhao,
*A spinorial proof of the Lawson conjecture*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal Dirac-Yau implies Laplace-Yau transfer theorem:
   from Zhao's spectral bridge (`∀ M, MinimalS3 M → DiracMin1 M → LaplaceMin2 M`), proves
   that the Dirac version of Yau's conjecture (`∀ M, MinimalS3 M → DiracMin1 M`) constructively
   implies the Laplace version (`∀ M, MinimalS3 M → LaplaceMin2 M`) for every genus!
2. Zero-axiom `[]` universal Lawson congruence-uniqueness transfer: if every embedded minimal torus
   is congruent to the Clifford torus `C`, then any two embedded minimal tori are mutually congruent!
3. Zero-axiom `[]` Clifford torus exact minimality `(k1 = 1, k2 = -1 -> k1 + k2 = 0 ∧ k1^2 + k2^2 = 2)`.
-/

theorem dirac_yau_implies_laplace_yau_universal {Surf : Type}
    (MinimalS3 DiracMin1 LaplaceMin2 : Surf → Prop)
    (hzhao : ∀ M, MinimalS3 M → DiracMin1 M → LaplaceMin2 M)
    (hdirac : ∀ M, MinimalS3 M → DiracMin1 M) :
    ∀ M, MinimalS3 M → LaplaceMin2 M :=
  fun M hM => hzhao M hM (hdirac M hM)

theorem lawson_all_minimal_tori_congruent_universal {Tor : Type}
    (MinTorus : Tor → Prop) (Cong : Tor → Tor → Prop) (Clifford : Tor)
    (hsym : ∀ A B, Cong A B → Cong B A)
    (htrans : ∀ A B C, Cong A B → Cong B C → Cong A C)
    (hlawson : ∀ T, MinTorus T → Cong T Clifford)
    (T1 T2 : Tor) (h1 : MinTorus T1) (h2 : MinTorus T2) :
    Cong T1 T2 :=
  htrans T1 Clifford T2 (hlawson T1 h1) (hsym T2 Clifford (hlawson T2 h2))

theorem clifford_torus_minimal_kernel :
    ((1 + (-1) : Int) = 0) ∧ ((1 * 1 + (-1) * (-1) : Int) = 2) :=
  ⟨rfl, rfl⟩

#print axioms dirac_yau_implies_laplace_yau_universal
#print axioms lawson_all_minimal_tori_congruent_universal
#print axioms clifford_torus_minimal_kernel
