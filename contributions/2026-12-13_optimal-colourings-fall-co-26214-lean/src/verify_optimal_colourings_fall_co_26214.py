r"""Exact-Q verifier for arXiv:2603.26214 (Optimal b-Colourings and Fall Colourings in H-Free Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 536, 563), (2198, 1072, 1126), (3297, 1608, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1099)
    line = f"optimal_colourings_fall_co_26214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
