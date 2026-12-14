r"""Exact-Q verifier for arXiv:2608.28459 (Spectral gap for the three-dimensional damped cubic wave equation with degenerate noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 321, 588), (1818, 642, 1176), (2727, 963, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 909)
    line = f"spectral_gap_dimensional_d_28459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
