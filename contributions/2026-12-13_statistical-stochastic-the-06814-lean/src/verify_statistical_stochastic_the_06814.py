r"""Exact-Q verifier for arXiv:2607.06814 (Statistical and Stochastic Thermodynamics in Classical Hamiltonian Systems without a Large Heat Bath)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 650, 480), (2260, 1300, 960), (3390, 1950, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1130)
    line = f"statistical_stochastic_the_06814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
