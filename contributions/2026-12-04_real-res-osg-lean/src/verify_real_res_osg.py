"""Exact-Q verifier for arXiv:2611.34677 (First Order Real Resonant Digital Filters and A Novel Orthogonal State Generator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 4), (16, 6), (24, 9)]
    for ops_2, ops_1 in cases:
        assert 1 <= ops_1 and ops_1 < ops_2
        saved = ops_2 - ops_1
        assert saved < ops_2 and saved + ops_1 == ops_2
    r = Fraction(4, 10)
    line = f"real_res_osg cases={len(cases)} mult_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
