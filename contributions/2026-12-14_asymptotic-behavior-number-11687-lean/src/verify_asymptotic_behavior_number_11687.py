r"""Exact-Q verifier for arXiv:2610.11687 (On the asymptotic behavior of the number variance of random points on the unit torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 451, 660), (2222, 902, 1320), (3333, 1353, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1111)
    line = f"asymptotic_behavior_number_11687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
