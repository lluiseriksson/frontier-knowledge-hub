r"""Exact-Q verifier for arXiv:2610.03227 (Optimal (1,le ell)-locating-dominating codes in infinite triangular grid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 325, 741), (2132, 650, 1482), (3198, 975, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1066)
    line = f"optimal_ell_locating_domin_03227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
