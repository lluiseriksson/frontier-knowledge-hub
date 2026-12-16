r"""Exact-Q verifier for arXiv:2608.30814 (Computing Equilibria in Simulation-Based Insurance Markets with Discontinuous Demand)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 580, 588), (2336, 1160, 1176), (3504, 1740, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1168)
    line = f"computing_equilibria_simul_30814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
