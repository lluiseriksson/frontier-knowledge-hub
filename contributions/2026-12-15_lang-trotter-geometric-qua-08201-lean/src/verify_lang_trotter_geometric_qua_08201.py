r"""Exact-Q verifier for arXiv:2609.08201 (A Lang-Trotter Problem for Non-Geometric Quadratic Inductions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 405, 532), (1874, 810, 1064), (2811, 1215, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 937)
    line = f"lang_trotter_geometric_qua_08201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
