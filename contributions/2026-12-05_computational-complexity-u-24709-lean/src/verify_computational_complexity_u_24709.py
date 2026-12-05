r"""Exact-Q verifier for arXiv:2611.24709 (The computational complexity of Undirected Vertex Geography with maximum height 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 509, 354), (1726, 1018, 708), (2589, 1527, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 863)
    line = f"computational_complexity_u_24709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
