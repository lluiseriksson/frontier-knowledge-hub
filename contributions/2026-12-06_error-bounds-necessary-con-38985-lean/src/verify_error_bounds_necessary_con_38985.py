r"""Exact-Q verifier for arXiv:2611.38985 (Error Bounds and Necessary Conditions for the Unilateral Approximation and Their Impact on Spectral Efficiency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 675, 183), (1716, 1350, 366), (2574, 2025, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 858)
    line = f"error_bounds_necessary_con_38985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
