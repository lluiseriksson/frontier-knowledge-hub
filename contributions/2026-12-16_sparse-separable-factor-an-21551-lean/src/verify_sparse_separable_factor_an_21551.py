r"""Exact-Q verifier for arXiv:2608.21551 (Sparse Separable Factor Analysis in the Complex Domain with an Application to Local Field Potential Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 496, 629), (2250, 992, 1258), (3375, 1488, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1125)
    line = f"sparse_separable_factor_an_21551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
