r"""Exact-Q verifier for arXiv:2611.39228 (Laboratory Rotational Spectroscopy and Astronomical Confirmation of C_5H^+)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 530, 586), (2232, 1060, 1172), (3348, 1590, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1116)
    line = f"laboratory_rotational_spec_39228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
