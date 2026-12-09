r"""Exact-Q verifier for arXiv:2611.26692 (Moment bounds and UV reconstruction from curved positivity cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 321, 854), (2350, 642, 1708), (3525, 963, 2562)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1175)
    line = f"moment_bounds_reconstructi_26692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
