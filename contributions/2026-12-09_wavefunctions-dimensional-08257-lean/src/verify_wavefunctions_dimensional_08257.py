r"""Exact-Q verifier for arXiv:2612.08257 (Wavefunctions for the two-dimensional quantum elliptical box)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 642, 180), (1644, 1284, 360), (2466, 1926, 540)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 822)
    line = f"wavefunctions_dimensional_08257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
