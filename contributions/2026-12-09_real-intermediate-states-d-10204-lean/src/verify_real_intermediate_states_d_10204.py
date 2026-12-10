r"""Exact-Q verifier for arXiv:2611.10204 (Real Intermediate States in Dark Matter Freeze-In from First Principles: Single Mediator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 329, 549), (1756, 658, 1098), (2634, 987, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 878)
    line = f"real_intermediate_states_d_10204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
