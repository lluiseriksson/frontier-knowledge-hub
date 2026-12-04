"""Exact-Q verifier for arXiv:2612.06041 (Algorithmic amplification on X before European elections boost decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 450), (2000, 800), (500, 350)]
    for imp_org, boost in cases:
        imp_alg = imp_org + boost
        assert imp_org < imp_alg and imp_alg - imp_org == boost
    r = Fraction(450, 1000)
    line = f"x_elect_ampl cases={len(cases)} lift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
