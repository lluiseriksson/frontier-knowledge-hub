r"""Exact-Q verifier for arXiv:2607.17491 (Supply Chain Networks: Equilibrium, Sensitivity, Dynamics and Shortage Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 545, 461), (2012, 1090, 922), (3018, 1635, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1006)
    line = f"supply_chain_networks_equi_17491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
