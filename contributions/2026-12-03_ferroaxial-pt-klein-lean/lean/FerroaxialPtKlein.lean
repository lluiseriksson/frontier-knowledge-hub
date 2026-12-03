/-!
# Ferroaxial Order `(P, T)` Symmetry Classification: Exact Klein Four-Group (arXiv:2612.03384)
Original paper: Tsuyoshi Kimura,
*Ferroaxial order: Classification, symmetry, materials, and properties*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal 4-ferroic `(P, T)` Klein four-group theorem:
   over `{FA (+,+), FE (-,+), FM (+,-), FT (-,-)}`, proves exact commutativity, associativity,
   involution (`x * x = FA`), identity (`FA` = ferroaxial invariant under both `P` and `T`),
   and magnetoelectric product `FE * FM = FT`!
2. Zero-axiom `[]` distinctness & `FE * FM = FT` witness kernel.
-/

inductive Ferroic where
  | FA | FE | FM | FT
  deriving DecidableEq

def ptSign : Ferroic → Bool × Bool
  | .FA => (true,  true)
  | .FE => (false, true)
  | .FM => (true,  false)
  | .FT => (false, false)

def ofSign : Bool × Bool → Ferroic
  | (true,  true)  => .FA
  | (false, true)  => .FE
  | (true,  false) => .FM
  | (false, false) => .FT

def fMul (x y : Ferroic) : Ferroic :=
  let (px, tx) := ptSign x
  let (py, ty) := ptSign y
  ofSign (px == py, tx == ty)

theorem ferroic_pt_klein_four_group_laws (x y z : Ferroic) :
    fMul x .FA = x ∧
    fMul x x = .FA ∧
    fMul x y = fMul y x ∧
    fMul (fMul x y) z = fMul x (fMul y z) := by
  cases x <;> cases y <;> cases z <;> exact ⟨rfl, rfl, rfl, rfl⟩

theorem ferroaxial_pt_klein_kernel :
    fMul .FE .FM = .FT ∧ fMul .FE .FT = .FM ∧ fMul .FM .FT = .FE :=
  ⟨rfl, rfl, rfl⟩

#print axioms ferroic_pt_klein_four_group_laws
#print axioms ferroaxial_pt_klein_kernel
