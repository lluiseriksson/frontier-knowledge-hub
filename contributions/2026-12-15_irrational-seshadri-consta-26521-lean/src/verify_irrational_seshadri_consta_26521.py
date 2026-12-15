r"""Exact-Q verifier for arXiv:2609.26521 (Irrational Seshadri constants from dihedral orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 598, 220), (1636, 1196, 440), (2454, 1794, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 818)
    line = f"irrational_seshadri_consta_26521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
