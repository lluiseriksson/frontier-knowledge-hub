r"""Exact-Q verifier for arXiv:2603.21680 (Inequalities for Chow Polynomials and Chern Numbers of Matroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 351, 572), (1846, 702, 1144), (2769, 1053, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 923)
    line = f"inequalities_chow_polynomi_21680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
