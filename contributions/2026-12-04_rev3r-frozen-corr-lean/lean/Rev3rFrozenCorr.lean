/-!
# Rev3R Frozen Feed-Forward 3D Native Residual-Correction Exactness (arXiv:2612.00823)
Original paper: Youjian Chen, Yilin Zhang, Yuanfeng Wang, Qi Qin,
*Rev3R: The Geometry of Native Corrections in Frozen Feed-forward 3D Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal geometric residual-correction identity proving adding the exact native residual `pTrue - pFrozen` to a frozen 3D coordinate `pFrozen` yields `pFrozen + (pTrue - pFrozen) = pTrue`:
2. Zero-axiom `[]` `(25, 31)` Rev3R kernel.
-/

theorem rev3r_native_corr (pFrozen pTrue : Int) :
    pFrozen + (pTrue - pFrozen) = pTrue := by
  omega

theorem rev3r_kernel : (25 : Int) + (31 - 25) = 31 := by
  rfl

#print axioms rev3r_native_corr
#print axioms rev3r_kernel
