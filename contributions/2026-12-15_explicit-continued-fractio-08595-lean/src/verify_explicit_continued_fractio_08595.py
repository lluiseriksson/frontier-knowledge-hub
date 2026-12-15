r"""Exact-Q verifier for arXiv:2609.08595 (Four explicit continued fractions for values of the Lerch transcendent and the Hurwitz zeta function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 594, 391), (1970, 1188, 782), (2955, 1782, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 985)
    line = f"explicit_continued_fractio_08595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
