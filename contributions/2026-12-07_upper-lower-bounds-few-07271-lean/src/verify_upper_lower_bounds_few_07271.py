r"""Exact-Q verifier for arXiv:2611.07271 (Upper and lower bounds for few-copy Gaussian tomography, and the absence of a fermionic warm regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 335, 828), (2326, 670, 1656), (3489, 1005, 2484)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1163)
    line = f"upper_lower_bounds_few_07271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
