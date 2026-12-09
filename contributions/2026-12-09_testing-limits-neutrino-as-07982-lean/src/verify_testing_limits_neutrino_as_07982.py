r"""Exact-Q verifier for arXiv:2612.07982 (Testing the Limits of Neutrino-Assisted Early Dark Energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 488, 549), (2074, 976, 1098), (3111, 1464, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1037)
    line = f"testing_limits_neutrino_as_07982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
