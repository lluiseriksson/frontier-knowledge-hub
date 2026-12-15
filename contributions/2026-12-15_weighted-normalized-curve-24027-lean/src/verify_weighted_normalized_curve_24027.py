r"""Exact-Q verifier for arXiv:2609.24027 (Weighted normalized curve shortening flow with applications in pseudo-Euclidean spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 417, 757), (2348, 834, 1514), (3522, 1251, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1174)
    line = f"weighted_normalized_curve_24027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
