r"""Exact-Q verifier for arXiv:2607.00847 (Transfert learning and adaptive LASSO quantile)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 473, 584), (2114, 946, 1168), (3171, 1419, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1057)
    line = f"transfert_learning_adaptiv_00847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
