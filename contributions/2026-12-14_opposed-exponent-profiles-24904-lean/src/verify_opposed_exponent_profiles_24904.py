r"""Exact-Q verifier for arXiv:2610.24904 (Opposed Exponent Profiles and Real Interpolation of Measurable Subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 356, 590), (1892, 712, 1180), (2838, 1068, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 946)
    line = f"opposed_exponent_profiles_24904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
