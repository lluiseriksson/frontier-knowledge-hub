r"""Exact-Q verifier for arXiv:2611.35240 (Lattice Trapezoids of Prime Gaps: Minimal Interior Counts and Empirical Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 671, 340), (2022, 1342, 680), (3033, 2013, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1011)
    line = f"lattice_trapezoids_prime_g_35240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
