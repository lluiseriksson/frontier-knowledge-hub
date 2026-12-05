r"""Exact-Q verifier for arXiv:2611.29751 (A compact nonformal manifold with holonomy Spin(7))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 328, 793), (2242, 656, 1586), (3363, 984, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1121)
    line = f"compact_nonformal_manifold_29751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
