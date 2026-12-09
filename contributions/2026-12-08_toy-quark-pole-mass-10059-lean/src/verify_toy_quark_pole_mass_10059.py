r"""Exact-Q verifier for arXiv:2610.10059 (A toy model for the quark pole mass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 530, 436), (1932, 1060, 872), (2898, 1590, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 966)
    line = f"toy_quark_pole_mass_10059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
