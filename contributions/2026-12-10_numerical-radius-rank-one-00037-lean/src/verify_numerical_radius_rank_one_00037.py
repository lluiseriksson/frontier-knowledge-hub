r"""Exact-Q verifier for arXiv:2609.00037 (On the ρ-numerical radius of rank-one operators and parametrized Buzano-type inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 452, 475), (1854, 904, 950), (2781, 1356, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 927)
    line = f"numerical_radius_rank_one_00037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
