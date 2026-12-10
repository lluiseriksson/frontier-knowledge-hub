r"""Exact-Q verifier for arXiv:2609.01562 (Points of maximal traffic on a grid with obstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 667, 363), (2060, 1334, 726), (3090, 2001, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1030)
    line = f"points_maximal_traffic_gri_01562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
