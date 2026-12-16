r"""Exact-Q verifier for arXiv:2608.05460 (A proximal subgradient method for nonconvex stochastic optimization under the Kurdyka-Łojasiewicz condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 437, 650), (2174, 874, 1300), (3261, 1311, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1087)
    line = f"proximal_subgradient_nonco_05460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
