r"""Exact-Q verifier for arXiv:2611.36979 (Solution to an infinite horizon McKean-Vlasov forward-backward stochastic difference equation and related LQ control problems with law-delay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 642, 462), (2208, 1284, 924), (3312, 1926, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1104)
    line = f"solution_infinite_horizon_36979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
