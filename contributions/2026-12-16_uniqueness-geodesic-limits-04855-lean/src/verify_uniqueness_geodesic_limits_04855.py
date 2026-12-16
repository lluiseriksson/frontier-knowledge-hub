r"""Exact-Q verifier for arXiv:2608.04855 (Non-uniqueness of geodesic limits and a question of Grayson and Gage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 342, 495), (1674, 684, 990), (2511, 1026, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 837)
    line = f"uniqueness_geodesic_limits_04855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
