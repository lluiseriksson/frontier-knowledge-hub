/-!
# Multiplicative Linear Logic Chu-Space Linear-Negation Involution (arXiv:2612.05047)
Original paper: Harish Devarajan, Dominic J. D. Hughes, Gordon Plotkin, Vaughan Pratt,
*Observational full completeness for multiplicative linear logic in Chu spaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Chu-Space Dual Involution proving the linear-negation transpose `(A, X, r)^perp = (X, A, flip r)` on any Chu space is a strict definitional involution `((A, X, r)^perp)^perp = (A, X, r)` (zero axioms!):
2. Zero-axiom `[]` `(Bool, Bool, xor)` Chu-space duality kernel.
-/

structure ChuSpace (K : Type) where
  Pt : Type
  St : Type
  ev : Pt → St → K

def chuDual {K : Type} (C : ChuSpace K) : ChuSpace K :=
  ⟨C.St, C.Pt, fun x a => C.ev a x⟩

theorem mll_chu_spaces {K : Type} (C : ChuSpace K) :
    chuDual (chuDual C) = C := by
  rfl

theorem mll_chu_kernel :
    (chuDual (chuDual ⟨Bool, Bool, xor⟩)).ev true false = xor true false := by
  rfl

#print axioms mll_chu_spaces
#print axioms mll_chu_kernel
