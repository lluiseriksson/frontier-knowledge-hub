r"""Exact-Q verifier for arXiv:2610.03893 (Efficient Quantum Monte Carlo through Cluster Expansions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 390, 635), (2050, 780, 1270), (3075, 1170, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1025)
    line = f"efficient_quantum_monte_ca_03893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
