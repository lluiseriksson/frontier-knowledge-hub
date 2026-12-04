/-!
# SU(3) Symmetry-Breaking Gell-Mann-Okubo Baryon Octet Mass Identity (arXiv:2612.03932)
Original paper: Raphael Krueger, Hermann Krebs, Evgeny Epelbaum,
*Two-meson exchange hyperon-nucleon potential with explicit SU(3) symmetry breaking I: Football and triangle diagrams*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gell-Mann-Okubo mass identity proving that under linear hypercharge `Y` and isospin `I(I+1) - Y^2/4` SU(3) breaking (scaled by 2), `2*(mN + mXi) = 3*mLam + mSig` holds identically for ALL `(m0, a, b)`:
2. Zero-axiom `[]` baryon-octet mass kernel.
-/

theorem gmo_baryon_octet_exact (m0 a b : Int) :
    let mN   := 2 * m0 + 2 * a + b
    let mXi  := 2 * m0 - 2 * a + b
    let mLam := 2 * m0
    let mSig := 2 * m0 + 4 * b
    2 * (mN + mXi) = 3 * mLam + mSig := by
  dsimp only
  omega

theorem gmo_kernel :
    let mN : Int := 2 * 1115 + 2 * (-190) + 39
    let mXi : Int := 2 * 1115 - 2 * (-190) + 39
    let mLam : Int := 2 * 1115
    let mSig : Int := 2 * 1115 + 4 * 39
    2 * (mN + mXi) = 3 * mLam + mSig := by
  decide

#print axioms gmo_baryon_octet_exact
#print axioms gmo_kernel
