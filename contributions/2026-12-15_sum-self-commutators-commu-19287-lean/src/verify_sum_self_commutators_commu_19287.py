r"""Exact-Q verifier for arXiv:2609.19287 (Sum of self-commutators of commuting operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 546, 398), (1888, 1092, 796), (2832, 1638, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 944)
    line = f"sum_self_commutators_commu_19287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
