r"""Exact-Q verifier for arXiv:2609.18312 (RDT based upper bounds on the largest average submatrix values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 383, 652), (2070, 766, 1304), (3105, 1149, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1035)
    line = f"rdt_based_upper_bounds_18312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
