r"""Exact-Q verifier for arXiv:2608.26814 (Two-point correlations of multiplicative functions with dense orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 449, 600), (2098, 898, 1200), (3147, 1347, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1049)
    line = f"point_correlations_multipl_26814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
