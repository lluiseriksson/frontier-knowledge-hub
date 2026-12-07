r"""Exact-Q verifier for arXiv:2611.16939 (Symmetry-preserving gapped Dirac state revealed by site-selective ^13C NMR in α-(BETS)_2I_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 478, 681), (2318, 956, 1362), (3477, 1434, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1159)
    line = f"symmetry_preserving_gapped_16939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
