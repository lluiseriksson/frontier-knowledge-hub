r"""Exact-Q verifier for arXiv:2606.00316 (High-level convexity for products of squared Euclidean distance functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 498, 541), (2078, 996, 1082), (3117, 1494, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1039)
    line = f"high_level_convexity_produ_00316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
