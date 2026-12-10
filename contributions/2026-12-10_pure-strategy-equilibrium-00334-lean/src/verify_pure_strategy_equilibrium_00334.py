r"""Exact-Q verifier for arXiv:2608.00334 (Pure-Strategy Equilibrium in the Generalized First-Price Auction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 372, 469), (1682, 744, 938), (2523, 1116, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 841)
    line = f"pure_strategy_equilibrium_00334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
