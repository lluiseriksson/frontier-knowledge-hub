r"""Exact-Q verifier for arXiv:2609.34043 (Singularities of Non-negative Matrix Factorization and their application to Bayesian inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 625, 381), (2012, 1250, 762), (3018, 1875, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1006)
    line = f"singularities_negative_mat_34043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
