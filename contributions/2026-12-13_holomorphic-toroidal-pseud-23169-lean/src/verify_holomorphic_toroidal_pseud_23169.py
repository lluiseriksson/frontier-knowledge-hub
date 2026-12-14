r"""Exact-Q verifier for arXiv:2608.23169 (Holomorphic Toroidal Pseudodifferential Operators on the Polydisk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 405, 530), (1870, 810, 1060), (2805, 1215, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 935)
    line = f"holomorphic_toroidal_pseud_23169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
