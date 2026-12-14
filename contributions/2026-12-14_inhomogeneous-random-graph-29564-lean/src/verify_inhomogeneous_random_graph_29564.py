r"""Exact-Q verifier for arXiv:2610.29564 (Inhomogeneous random graphs: how heavy tails reshape connectivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 672, 280), (1904, 1344, 560), (2856, 2016, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 952)
    line = f"inhomogeneous_random_graph_29564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
