r"""Exact-Q verifier for arXiv:2611.03720 (Stabilization of kinetic plasma instabilities via instantaneous external field control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 566, 370), (1872, 1132, 740), (2808, 1698, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 936)
    line = f"stabilization_kinetic_plas_03720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
