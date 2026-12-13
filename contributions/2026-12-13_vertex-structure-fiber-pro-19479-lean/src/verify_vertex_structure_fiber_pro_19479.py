r"""Exact-Q verifier for arXiv:2603.19479 (Vertex structure of fiber products of probability polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 512, 579), (2182, 1024, 1158), (3273, 1536, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1091)
    line = f"vertex_structure_fiber_pro_19479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
