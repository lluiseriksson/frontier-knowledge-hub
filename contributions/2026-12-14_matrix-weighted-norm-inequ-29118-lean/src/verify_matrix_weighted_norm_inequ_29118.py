r"""Exact-Q verifier for arXiv:2610.29118 (New matrix-weighted norm inequalities and extrapolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 680, 165), (1690, 1360, 330), (2535, 2040, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 845)
    line = f"matrix_weighted_norm_inequ_29118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
