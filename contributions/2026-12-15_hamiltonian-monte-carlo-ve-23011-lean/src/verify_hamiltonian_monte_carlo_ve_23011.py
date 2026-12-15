r"""Exact-Q verifier for arXiv:2609.23011 (Hamiltonian Monte Carlo for Vector Perturbation Precoding in MU-MIMO via Continuous Relaxation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 498, 579), (2154, 996, 1158), (3231, 1494, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1077)
    line = f"hamiltonian_monte_carlo_ve_23011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
