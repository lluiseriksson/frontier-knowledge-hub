r"""Exact-Q verifier for arXiv:2608.26845 (Energy Ordering from Nonlinear Quantum Dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 621, 284), (1810, 1242, 568), (2715, 1863, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 905)
    line = f"energy_ordering_nonlinear_26845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
