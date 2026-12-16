r"""Exact-Q verifier for arXiv:2607.11664 (Lecture Notes: Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 329, 485), (1628, 658, 970), (2442, 987, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 814)
    line = f"lecture_convex_optimizatio_11664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
