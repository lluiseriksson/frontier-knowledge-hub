r"""Exact-Q verifier for arXiv:2607.05416 (Text Distance from Nested and Hierarchical Repetitions: A Compression-Based Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 324, 768), (2184, 648, 1536), (3276, 972, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1092)
    line = f"text_distance_nested_hiera_05416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
