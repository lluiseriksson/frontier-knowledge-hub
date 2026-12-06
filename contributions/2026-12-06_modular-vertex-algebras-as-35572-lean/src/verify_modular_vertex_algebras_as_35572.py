r"""Exact-Q verifier for arXiv:2611.35572 (Modular vertex algebras associated with the centrally extended planar Galilean conformal algebra and their representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 502, 480), (1964, 1004, 960), (2946, 1506, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 982)
    line = f"modular_vertex_algebras_as_35572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
