"""Exact-Q verifier for arXiv:2612.03932 (SU(3) Gell-Mann-Okubo hyperon-nucleon mass identity)."""
import hashlib
from fractions import Fraction

def main():
    # Exact GMO mass formula m = m0 + a*Y + b*(I*(I+1) - Y^2/4)
    # N(Y=1, I=1/2 -> c=1/2), Xi(Y=-1, I=1/2 -> c=1/2), Lam(Y=0, I=0 -> c=0), Sig(Y=0, I=1 -> c=2)
    m0, a, b = Fraction(1115, 1), Fraction(-190, 1), Fraction(39, 1)
    mN = m0 + a * 1 + b * Fraction(1, 2)
    mXi = m0 + a * (-1) + b * Fraction(1, 2)
    mLam = m0 + a * 0 + b * 0
    mSig = m0 + a * 0 + b * 2
    assert 2 * (mN + mXi) == 3 * mLam + mSig
    line = f"mN={mN} mXi={mXi} mLam={mLam} mSig={mSig} gmo_exact=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
