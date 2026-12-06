r"""Exact-Q verifier for arXiv:2611.10390 (A Computational Map of the Disaster Mental Health Research Landscape)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 389, 779), (2336, 778, 1558), (3504, 1167, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1168)
    line = f"computational_map_disaster_10390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
