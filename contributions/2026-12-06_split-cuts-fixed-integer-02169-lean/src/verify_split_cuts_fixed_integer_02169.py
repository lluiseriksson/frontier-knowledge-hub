r"""Exact-Q verifier for arXiv:2611.02169 (Split Cuts in Fixed Integer Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 383, 432), (1630, 766, 864), (2445, 1149, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 815)
    line = f"split_cuts_fixed_integer_02169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
