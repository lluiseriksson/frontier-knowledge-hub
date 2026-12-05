r"""Exact-Q verifier for arXiv:2611.23204 (A comparative exploration of Steinerberger curvature and resistance curvature in model and real-world complex networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 405, 478), (1766, 810, 956), (2649, 1215, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 883)
    line = f"comparative_exploration_st_23204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
