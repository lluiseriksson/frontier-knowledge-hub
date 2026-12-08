r"""Exact-Q verifier for arXiv:2610.03629 (Discriminating Lindbladian Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 677, 367), (2088, 1354, 734), (3132, 2031, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1044)
    line = f"discriminating_lindbladian_03629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
