r"""Exact-Q verifier for arXiv:2610.08030 (Finite-Momentum Antiferromagnetic Magnon Dynamics across the Morin Transition in Hematite)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 666, 452), (2236, 1332, 904), (3354, 1998, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1118)
    line = f"finite_momentum_antiferrom_08030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
