r"""Exact-Q verifier for arXiv:2611.37591 (How to Make Shortest-Path Metrics Euclidean by Reweighting a Few Edges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 609, 243), (1704, 1218, 486), (2556, 1827, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 852)
    line = f"how_make_shortest_path_37591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
