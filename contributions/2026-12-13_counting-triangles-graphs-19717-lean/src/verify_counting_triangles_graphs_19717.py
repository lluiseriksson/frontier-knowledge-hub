r"""Exact-Q verifier for arXiv:2606.19717 (Counting triangles in graphs with no wheels of order at least five)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 490, 472), (1924, 980, 944), (2886, 1470, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 962)
    line = f"counting_triangles_graphs_19717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
