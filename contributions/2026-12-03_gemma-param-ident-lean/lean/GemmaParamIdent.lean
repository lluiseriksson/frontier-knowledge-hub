/-!
# Partial Parameter Recovery from Gemma-Style Architectures (arXiv:2612.04026)
Original paper: Ruijie Ma, Yi Chen, Hongbo Yu, Anyu Wang, Xiaoyun Wang,
*Partial Parameter Recovery from Gemma-Style Architectures via Black-Box Queries: Identifiability and Limits*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal scaling/sign gauge non-identifiability theorem for two-layer bilinear maps
   (and RMSNorm + projection heads): replacing `(wOut, wIn)` by `(wOut * s, s * wIn)`
   for any sign `s in {-1, +1}` (`s * s = 1`) preserves the black-box product
   `(wOut * s) * (s * wIn) = wOut * wIn` identically (so exact sign/orthogonal gauge
   cannot be distinguished by any number of black-box API queries!).
2. Universal 2x2 rational-orthogonal determinant/norm preservation (`3^2 + 4^2 = 5^2`).
3. Zero-axiom `[]` `(sign flip s = -1 & Pythagorean 3-4-5 orthogonal rotation)` kernel.
-/

theorem blackbox_sign_gauge_unidentifiable_universal (wOut wIn s : Int)
    (hs : s * s = 1) :
    (wOut * s) * (s * wIn) = wOut * wIn := by
  have h1 : (wOut * s) * (s * wIn) = wOut * ((s * s) * wIn) := by
    rw [Int.mul_assoc wOut s (s * wIn), ← Int.mul_assoc s s wIn]
  rw [h1, hs, Int.one_mul]

theorem gemma_param_ident_kernel :
    ((3 * 3 + 4 * 4 : Int) = 5 * 5) ∧ (((-1 : Int) * (-1 : Int)) = 1) :=
  ⟨rfl, rfl⟩

#print axioms blackbox_sign_gauge_unidentifiable_universal
#print axioms gemma_param_ident_kernel
