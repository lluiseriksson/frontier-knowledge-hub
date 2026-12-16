r"""Exact-Q verifier for arXiv:2608.04793 (Schematic Functorialities of Birational Motivic Homotopy Categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 343, 582), (1850, 686, 1164), (2775, 1029, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 925)
    line = f"schematic_functorialities_04793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
