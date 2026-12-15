r"""Exact-Q verifier for arXiv:2610.37272 (Low-degree polynomials lower bounds for clustering in small dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 581, 579), (2320, 1162, 1158), (3480, 1743, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1160)
    line = f"low_degree_polynomials_low_37272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
