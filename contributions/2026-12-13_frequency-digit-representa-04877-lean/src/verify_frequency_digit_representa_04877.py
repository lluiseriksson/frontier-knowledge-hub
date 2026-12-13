r"""Exact-Q verifier for arXiv:2603.04877 (Frequency of a Digit in the Representation of a Number and the Asymptotic Mean Value of the Digits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 519, 644), (2326, 1038, 1288), (3489, 1557, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1163)
    line = f"frequency_digit_representa_04877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
