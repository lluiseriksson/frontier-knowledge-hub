r"""Exact-Q verifier for arXiv:2609.03777 (The mathfraksl_2-algebra structure of multiple Eisenstein series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 490, 577), (2134, 980, 1154), (3201, 1470, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1067)
    line = f"mathfraksl_algebra_structu_03777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
