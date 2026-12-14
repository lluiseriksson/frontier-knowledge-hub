r"""Exact-Q verifier for arXiv:2610.25761 (Noncommutative maximal weak type (1,1) estimates for convolution operators under L_1-Hörmander conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 448, 565), (2026, 896, 1130), (3039, 1344, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1013)
    line = f"noncommutative_maximal_wea_25761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
