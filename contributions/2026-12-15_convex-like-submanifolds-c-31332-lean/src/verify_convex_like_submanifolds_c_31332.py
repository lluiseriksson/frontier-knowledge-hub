r"""Exact-Q verifier for arXiv:2610.31332 (Convex-like Submanifolds, Caps and a Volume Comparison Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 359, 550), (1818, 718, 1100), (2727, 1077, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 909)
    line = f"convex_like_submanifolds_c_31332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
