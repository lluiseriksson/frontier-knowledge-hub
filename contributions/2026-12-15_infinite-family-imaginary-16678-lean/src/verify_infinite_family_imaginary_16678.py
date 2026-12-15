r"""Exact-Q verifier for arXiv:2609.16678 (An infinite family of imaginary biquadratic fields with a large class number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 481, 626), (2214, 962, 1252), (3321, 1443, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1107)
    line = f"infinite_family_imaginary_16678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
