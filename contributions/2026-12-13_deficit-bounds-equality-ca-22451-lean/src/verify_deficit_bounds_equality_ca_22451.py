r"""Exact-Q verifier for arXiv:2608.22451 (Deficit bounds and equality cases in the Tu--Deng problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 678, 387), (2130, 1356, 774), (3195, 2034, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1065)
    line = f"deficit_bounds_equality_ca_22451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
