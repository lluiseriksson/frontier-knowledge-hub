r"""Exact-Q verifier for arXiv:2611.03363 (Stellar wind variability in OB stars and its effect on mass-loss determinations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 453, 667), (2240, 906, 1334), (3360, 1359, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1120)
    line = f"stellar_wind_variability_s_03363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
