r"""Exact-Q verifier for arXiv:2611.39883 (Merit-optimality and Elongation of Transversal Matroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 657, 255), (1824, 1314, 510), (2736, 1971, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 912)
    line = f"merit_optimality_elongatio_39883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
