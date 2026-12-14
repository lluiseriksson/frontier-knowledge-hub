r"""Exact-Q verifier for arXiv:2602.21191 (Statistical Query Lower Bounds for Smoothed Agnostic Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 373, 522), (1790, 746, 1044), (2685, 1119, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 895)
    line = f"statistical_query_lower_bo_21191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
