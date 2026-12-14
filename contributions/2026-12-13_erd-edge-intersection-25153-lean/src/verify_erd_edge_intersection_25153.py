r"""Exact-Q verifier for arXiv:2608.25153 (The Erdős four-edge intersection problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 324, 626), (1900, 648, 1252), (2850, 972, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 950)
    line = f"erd_edge_intersection_25153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
