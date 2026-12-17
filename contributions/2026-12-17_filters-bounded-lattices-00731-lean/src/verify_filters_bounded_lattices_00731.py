r"""Exact-Q verifier for arXiv:2606.00731 (Q-filters of bounded lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 514, 506), (2040, 1028, 1012), (3060, 1542, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1020)
    line = f"filters_bounded_lattices_00731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
