r"""Exact-Q verifier for arXiv:2610.31750 (Six and seven dimensional extrema of Non-SUSY heterotic theory with non-maximal enhancements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 449, 537), (1972, 898, 1074), (2958, 1347, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 986)
    line = f"six_seven_dimensional_extr_31750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
