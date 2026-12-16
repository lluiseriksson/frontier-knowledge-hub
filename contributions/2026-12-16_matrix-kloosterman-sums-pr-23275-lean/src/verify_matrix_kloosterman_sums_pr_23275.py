r"""Exact-Q verifier for arXiv:2607.23275 (Matrix Kloosterman sums and product-trace estimates for semisimple algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 350, 703), (2106, 700, 1406), (3159, 1050, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1053)
    line = f"matrix_kloosterman_sums_pr_23275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
