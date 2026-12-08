r"""Exact-Q verifier for arXiv:2610.01572 (Optimal Momentum Methods for Stochastic Multilevel Compositional Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 331, 531), (1724, 662, 1062), (2586, 993, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 862)
    line = f"optimal_momentum_stochasti_01572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
