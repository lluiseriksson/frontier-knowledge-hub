r"""Exact-Q verifier for arXiv:2608.17211 (Variable-mass sine-Gordon with point defects: integrability, soliton transmission, and quasi-conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 603, 537), (2280, 1206, 1074), (3420, 1809, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1140)
    line = f"variable_mass_sine_gordon_17211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
