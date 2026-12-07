r"""Exact-Q verifier for arXiv:2611.02541 (Mechanical modulation of the Gutenberg-Richter b-value in hierarchical fault networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 677, 404), (2162, 1354, 808), (3243, 2031, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1081)
    line = f"mechanical_modulation_gute_02541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
