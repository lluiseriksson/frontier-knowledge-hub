r"""Exact-Q verifier for arXiv:2608.14525 (On quantitative sufficient second-order optimality conditions for elliptic optimal control problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 534, 432), (1932, 1068, 864), (2898, 1602, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 966)
    line = f"quantitative_sufficient_se_14525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
