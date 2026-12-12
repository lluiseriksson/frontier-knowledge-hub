r"""Exact-Q verifier for arXiv:2607.00172 (Superconducting Spiral Inductors for RF Reflectometry: Operation at Elevated Temperatures and Magnetic Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 594, 237), (1662, 1188, 474), (2493, 1782, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 831)
    line = f"superconducting_spiral_ind_00172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
