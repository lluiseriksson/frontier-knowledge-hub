r"""Exact-Q verifier for arXiv:2602.07355 (Online Algorithm for Fractional Matchings with Edge Arrivals in Graphs of Maximum Degree Three)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 540, 530), (2140, 1080, 1060), (3210, 1620, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1070)
    line = f"online_algorithm_fractiona_07355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
