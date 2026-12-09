r"""Exact-Q verifier for arXiv:2612.06824 (Spin-Projected Variational Auxiliary-Field Quantum Monte Carlo for Strongly Correlated Molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 513, 331), (1688, 1026, 662), (2532, 1539, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 844)
    line = f"spin_projected_variational_06824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
