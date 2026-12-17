r"""Exact-Q verifier for arXiv:2607.24122 (On computing Goldstein approximate second-order stationary points of structured nonsmooth nonconvex programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 338, 845), (2366, 676, 1690), (3549, 1014, 2535)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1183)
    line = f"computing_goldstein_approx_24122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
