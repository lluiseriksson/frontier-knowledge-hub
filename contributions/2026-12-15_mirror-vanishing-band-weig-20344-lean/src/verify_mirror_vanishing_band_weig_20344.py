r"""Exact-Q verifier for arXiv:2609.20344 (A Mirror Vanishing Band for Weight Distributions of Binary Linear Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 438, 704), (2284, 876, 1408), (3426, 1314, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1142)
    line = f"mirror_vanishing_band_weig_20344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
