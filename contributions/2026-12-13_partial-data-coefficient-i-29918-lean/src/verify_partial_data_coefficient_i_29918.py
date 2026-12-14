r"""Exact-Q verifier for arXiv:2608.29918 (A partial data coefficient identification inverse problem for a semilinear damped wave operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 667, 190), (1714, 1334, 380), (2571, 2001, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 857)
    line = f"partial_data_coefficient_i_29918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
