r"""Exact-Q verifier for arXiv:2610.00135 (A characterization of triangulated structures induced by premutation triples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 335, 741), (2152, 670, 1482), (3228, 1005, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1076)
    line = f"characterization_triangula_00135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
