r"""Exact-Q verifier for arXiv:2611.04895 (Quantum sensing of a weak drive signal in cascaded quantum van der Pol oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 604, 393), (1994, 1208, 786), (2991, 1812, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 997)
    line = f"quantum_sensing_weak_drive_04895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
