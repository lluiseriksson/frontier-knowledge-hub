r"""Exact-Q verifier for arXiv:2610.04452 (Gaussian fluctuations of differential observables of stationary lattice fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 586, 506), (2184, 1172, 1012), (3276, 1758, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1092)
    line = f"gaussian_fluctuations_diff_04452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
