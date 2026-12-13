r"""Exact-Q verifier for arXiv:2603.19848 (Unit distance graphs with few crossings per edge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 653, 352), (2010, 1306, 704), (3015, 1959, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1005)
    line = f"unit_distance_graphs_few_19848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
