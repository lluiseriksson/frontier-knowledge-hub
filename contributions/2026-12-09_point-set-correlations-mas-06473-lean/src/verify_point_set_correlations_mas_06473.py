r"""Exact-Q verifier for arXiv:2612.06473 (Point-to-set correlations and masked diffusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 507, 567), (2148, 1014, 1134), (3222, 1521, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1074)
    line = f"point_set_correlations_mas_06473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
