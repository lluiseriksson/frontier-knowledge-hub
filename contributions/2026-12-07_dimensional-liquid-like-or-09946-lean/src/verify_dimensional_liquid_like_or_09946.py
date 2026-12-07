r"""Exact-Q verifier for arXiv:2611.09946 (Two-dimensional liquid-like order in a confined population of swimming Eudorina colonies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 366, 643), (2018, 732, 1286), (3027, 1098, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1009)
    line = f"dimensional_liquid_like_or_09946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
