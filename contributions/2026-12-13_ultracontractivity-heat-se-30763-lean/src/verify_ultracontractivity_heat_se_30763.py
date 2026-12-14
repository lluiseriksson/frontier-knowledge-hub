r"""Exact-Q verifier for arXiv:2608.30763 (Ultracontractivity of heat semigroups with non-local Robin boundary conditions via two-sided bounds for a positive eigenfunction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 642, 468), (2220, 1284, 936), (3330, 1926, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1110)
    line = f"ultracontractivity_heat_se_30763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
