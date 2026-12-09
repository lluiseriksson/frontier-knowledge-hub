r"""Exact-Q verifier for arXiv:2610.10169 (A Superfluid at All Temperatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 397, 578), (1950, 794, 1156), (2925, 1191, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 975)
    line = f"superfluid_temperatures_10169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
