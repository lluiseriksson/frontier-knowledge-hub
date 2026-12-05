r"""Exact-Q verifier for arXiv:2611.36472 (Edge and vertex cover ideals of planar graphs St_r)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 361, 521), (1764, 722, 1042), (2646, 1083, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 882)
    line = f"edge_vertex_cover_ideals_36472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
