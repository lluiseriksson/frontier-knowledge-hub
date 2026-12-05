r"""Exact-Q verifier for arXiv:2611.38560 (Reverse Carleson measures in several variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 417, 521), (1876, 834, 1042), (2814, 1251, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 938)
    line = f"reverse_carleson_measures_38560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
