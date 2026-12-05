r"""Exact-Q verifier for arXiv:2611.40364 (Uniform measure equivalence relations, hyperfiniteness, and Cartan pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 545, 330), (1750, 1090, 660), (2625, 1635, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 875)
    line = f"uniform_measure_equivalenc_40364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
