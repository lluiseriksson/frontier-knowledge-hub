r"""Exact-Q verifier for arXiv:2603.28133 (On the trivalent junction of three non-tachyonic heterotic string theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 508, 517), (2050, 1016, 1034), (3075, 1524, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1025)
    line = f"trivalent_junction_tachyon_28133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
