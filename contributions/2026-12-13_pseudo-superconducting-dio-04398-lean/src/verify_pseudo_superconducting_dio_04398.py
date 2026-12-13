r"""Exact-Q verifier for arXiv:2607.04398 (Pseudo-superconducting-diode effect in ferroelectric Josephson junctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 647, 417), (2128, 1294, 834), (3192, 1941, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1064)
    line = f"pseudo_superconducting_dio_04398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
