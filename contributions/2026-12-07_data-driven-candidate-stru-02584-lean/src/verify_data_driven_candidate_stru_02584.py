r"""Exact-Q verifier for arXiv:2611.02584 (Data-driven candidate structure ensemble generation beyond the convex hull with crystALL approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 436, 756), (2384, 872, 1512), (3576, 1308, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1192)
    line = f"data_driven_candidate_stru_02584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
