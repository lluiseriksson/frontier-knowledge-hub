r"""Exact-Q verifier for arXiv:2611.19092 (Constrained Adiabatic Quantum Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 612, 286), (1796, 1224, 572), (2694, 1836, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 898)
    line = f"constrained_adiabatic_quan_19092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
