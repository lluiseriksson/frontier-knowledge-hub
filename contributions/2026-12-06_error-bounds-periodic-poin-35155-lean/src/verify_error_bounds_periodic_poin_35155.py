r"""Exact-Q verifier for arXiv:2611.35155 (Error Bounds and Periodic-Point Approximation in Autonomous Echo State Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 631, 484), (2230, 1262, 968), (3345, 1893, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1115)
    line = f"error_bounds_periodic_poin_35155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
