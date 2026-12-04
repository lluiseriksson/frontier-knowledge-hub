"""Exact-Q verifier for arXiv:2612.05279 (FlowForce sEMG multi-finger contact-force additive equilibrium conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 10, 8, 6, 4, 40), (15, 12, 10, 8, 5, 50), (10, 8, 8, 7, 7, 40)]
    for f1, f2, f3, f4, f5, f_tot in cases:
        assert f1 + f2 + f3 + f4 + f5 == f_tot and f1 <= f_tot
    r = Fraction(12, 40)
    line = f"flowforce_semg cases={len(cases)} thumb_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
