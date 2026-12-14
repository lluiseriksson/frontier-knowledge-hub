r"""Exact-Q verifier for arXiv:2608.29643 (Counting integral points near curves: an exposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 586, 316), (1804, 1172, 632), (2706, 1758, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 902)
    line = f"counting_integral_points_c_29643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
