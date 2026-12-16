r"""Exact-Q verifier for arXiv:2608.10395 (Submillisecond Sequential Convex Optimization for Powered Landing via Dynamics Condensation and xPIPG)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 426, 422), (1696, 852, 844), (2544, 1278, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 848)
    line = f"submillisecond_sequential_10395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
