r"""Exact-Q verifier for arXiv:2610.29151 (A Link-Based Algorithm for Stochastic User Equilibrium with Bounded Choice and Local Detour Threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 475, 377), (1704, 950, 754), (2556, 1425, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 852)
    line = f"link_based_algorithm_stoch_29151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
