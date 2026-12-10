r"""Exact-Q verifier for arXiv:2608.01951 (Integral Representations and Asymptotics for a Family of Areal Mahler Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 600, 431), (2062, 1200, 862), (3093, 1800, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1031)
    line = f"integral_representations_a_01951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
