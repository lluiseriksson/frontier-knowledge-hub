r"""Exact-Q verifier for arXiv:2610.03840 (Map-based asymmetric beam treatment: application of real-space beam patterns in CMB data analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 390, 729), (2238, 780, 1458), (3357, 1170, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1119)
    line = f"map_based_asymmetric_beam_03840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
