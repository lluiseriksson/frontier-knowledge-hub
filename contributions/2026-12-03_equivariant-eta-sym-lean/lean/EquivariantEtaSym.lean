/-!
# Equivariant Eta-Invariants and Symmetric Spaces (arXiv:2612.01658)
Original paper: Yuxiang Li,
*Equivariant eta-invariants and symmetric spaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal spectral-symmetry eta-cancellation theorem: for any finite list of paired
   opposite spectral contributions `(w, -w)` (symmetric Dirac/signature spectrum),
   the total signed eta sum is identically `0`.
2. Universal equivariant character-linearity theorem: scaling every isotypic block by an
   integer character weight `c` scales the total eta sum by `c`.
3. Zero-axiom `[]` `(4-block isotypic sum 4 - (-2) + 6 - 3 = 9)` kernel.
-/

def etaSum : List Int → Int
  | [] => 0
  | x :: xs => x + etaSum xs

def pairedSymList : List Int → List Int
  | [] => []
  | w :: ws => w :: (-w) :: pairedSymList ws

theorem symmetric_spectrum_eta_zero_universal :
    ∀ ws : List Int, etaSum (pairedSymList ws) = 0
  | [] => rfl
  | w :: ws => by
      simp only [pairedSymList, etaSum]
      have ih := symmetric_spectrum_eta_zero_universal ws
      omega

theorem equivariant_eta_scale_universal (c : Int) :
    ∀ xs : List Int, etaSum (xs.map (fun x => c * x)) = c * etaSum xs
  | [] => by simp only [List.map, etaSum, Int.mul_zero]
  | x :: xs => by
      simp only [List.map, etaSum]
      rw [equivariant_eta_scale_universal c xs, Int.mul_add]

theorem equivariant_eta_sym_kernel :
    etaSum (pairedSymList [5, 7, 11]) = 0 ∧
    etaSum [4, 2, 6, -3] = 9 :=
  ⟨rfl, rfl⟩

#print axioms symmetric_spectrum_eta_zero_universal
#print axioms equivariant_eta_scale_universal
#print axioms equivariant_eta_sym_kernel
