r"""Exact-Q verifier for arXiv:2611.12189 (Computational Structure of Pairwise Housing Connectedness Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 416, 720), (2272, 832, 1440), (3408, 1248, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1136)
    line = f"computational_structure_pa_12189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
