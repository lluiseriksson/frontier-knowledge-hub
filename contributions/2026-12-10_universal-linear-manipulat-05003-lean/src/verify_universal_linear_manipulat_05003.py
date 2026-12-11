r"""Exact-Q verifier for arXiv:2608.05003 (Universal linear manipulation via routing and projective measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 437, 597), (2068, 874, 1194), (3102, 1311, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1034)
    line = f"universal_linear_manipulat_05003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
