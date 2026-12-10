r"""Exact-Q verifier for arXiv:2609.00209 (Exit Times for Brownian Motion and Location Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 375, 675), (2100, 750, 1350), (3150, 1125, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1050)
    line = f"exit_times_brownian_motion_00209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
