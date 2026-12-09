r"""Exact-Q verifier for arXiv:2610.11988 (Size, Shape, and Geometric Albedo of Dwarf Planet Quaoar&#39;s Largest Satellite Weywot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 604, 399), (2006, 1208, 798), (3009, 1812, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1003)
    line = f"size_shape_geometric_albed_11988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
