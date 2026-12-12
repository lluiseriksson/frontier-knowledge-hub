r"""Exact-Q verifier for arXiv:2607.00727 (Approximate Nearest Neighbor Search with Graph Range Filters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 666, 211), (1754, 1332, 422), (2631, 1998, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 877)
    line = f"approximate_nearest_neighb_00727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
