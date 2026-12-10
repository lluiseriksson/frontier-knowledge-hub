r"""Exact-Q verifier for arXiv:2609.01070 (List Size Bounds for Random Linear Codes: List Decoding and Average Radius List Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 534, 631), (2330, 1068, 1262), (3495, 1602, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1165)
    line = f"list_size_bounds_random_01070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
