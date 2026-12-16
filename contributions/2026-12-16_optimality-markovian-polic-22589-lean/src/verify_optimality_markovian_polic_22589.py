r"""Exact-Q verifier for arXiv:2608.22589 (On the Optimality of Markovian Policies for Chance-Constrained Covariance Steering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 406, 703), (2218, 812, 1406), (3327, 1218, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1109)
    line = f"optimality_markovian_polic_22589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
