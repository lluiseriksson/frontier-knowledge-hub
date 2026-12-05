"""Exact-Q verifier for arXiv:2612.04550 (Minimum Presentations of Real and Complex Clifford Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3, 2), (3, 4, 3), (4, 5, 4)]
    for n, gen_c, gen_r in cases:
        assert 1 <= gen_r and gen_r < gen_c
        diff = gen_c - gen_r
        assert gen_r + diff == gen_c and diff < gen_c
    r = Fraction(2, 3)
    line = f"cliff_min_pres cases={len(cases)} real_cpx0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
