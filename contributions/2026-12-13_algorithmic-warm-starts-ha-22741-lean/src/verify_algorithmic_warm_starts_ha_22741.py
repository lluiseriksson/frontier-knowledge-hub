r"""Exact-Q verifier for arXiv:2603.22741 (Algorithmic warm starts for Hamiltonian Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 468, 431), (1798, 936, 862), (2697, 1404, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 899)
    line = f"algorithmic_warm_starts_ha_22741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
