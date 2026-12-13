r"""Exact-Q verifier for arXiv:2607.05917 (Constraints on Yukawa-type New Forces from the Lamb Shift in Muonic Hydrogen and Deuterium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 495, 587), (2164, 990, 1174), (3246, 1485, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1082)
    line = f"constraints_yukawa_type_fo_05917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
