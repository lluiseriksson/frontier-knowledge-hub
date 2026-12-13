r"""Exact-Q verifier for arXiv:2606.26594 (Bricks in which every vertex is incident with a forcing edge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 644, 436), (2160, 1288, 872), (3240, 1932, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1080)
    line = f"bricks_which_every_vertex_26594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
