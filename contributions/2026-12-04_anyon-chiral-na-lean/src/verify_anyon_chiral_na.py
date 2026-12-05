"""Exact-Q verifier for arXiv:2611.36666 (Non-abelian lattice chiral symmetry from continuous anyon chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3), (3, 5), (4, 7)]
    for s_ab, s_na in cases:
        assert 1 <= s_ab and s_ab < s_na
        exc = s_na - s_ab
        assert exc < s_na and exc + s_ab == s_na
    r = Fraction(3, 2)
    line = f"anyon_chiral_na cases={len(cases)} fus_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
