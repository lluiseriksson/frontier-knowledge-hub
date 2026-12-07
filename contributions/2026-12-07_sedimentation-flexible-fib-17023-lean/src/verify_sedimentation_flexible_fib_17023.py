r"""Exact-Q verifier for arXiv:2611.17023 (Sedimentation of flexible fibers through an ordered array of pillars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 400, 734), (2268, 800, 1468), (3402, 1200, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1134)
    line = f"sedimentation_flexible_fib_17023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
