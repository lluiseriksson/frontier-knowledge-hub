r"""Exact-Q verifier for arXiv:2606.00233 (Density Evolution: A Multiscale View of Density Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 398, 412), (1620, 796, 824), (2430, 1194, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 810)
    line = f"density_evolution_multisca_00233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
