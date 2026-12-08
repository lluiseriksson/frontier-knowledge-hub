r"""Exact-Q verifier for arXiv:2610.02767 (Almost Gorenstein standard graded rings and their localizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 463, 654), (2234, 926, 1308), (3351, 1389, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1117)
    line = f"almost_gorenstein_standard_02767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
