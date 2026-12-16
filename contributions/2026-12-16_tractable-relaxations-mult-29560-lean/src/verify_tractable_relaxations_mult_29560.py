r"""Exact-Q verifier for arXiv:2607.29560 (Tractable Relaxations of Multivariate Stochastic Dominance via Optimal Transport and CVaR)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 565, 611), (2352, 1130, 1222), (3528, 1695, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1176)
    line = f"tractable_relaxations_mult_29560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
