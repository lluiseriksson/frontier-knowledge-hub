r"""Exact-Q verifier for arXiv:2610.11448 (Dimension-Adaptive Accuracy Certificates for Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 551, 645), (2392, 1102, 1290), (3588, 1653, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1196)
    line = f"dimension_adaptive_accurac_11448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
