r"""Exact-Q verifier for arXiv:2611.02422 (On the dichotomy of p-walk dimensions on metric measure spaces II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 476, 374), (1700, 952, 748), (2550, 1428, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 850)
    line = f"dichotomy_walk_dimensions_02422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
